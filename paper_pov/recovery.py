"""Fail-closed decision for requesting the EXISTING single-writer paper workflow.

Never scans, trades, changes the ledger or claims a dispatch was executed.
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import os
import subprocess
from pathlib import Path

from .ledger import verify
from .monitor import UTC, instant, matched_scheduled_slots, scheduled_slots
from .segmented_storage import MAX_RAW_BYTES

MESSAGE = re.compile(r"paper: (?:immutable|atomic packed) scan ([1-9][0-9]*) source ([0-9a-f]{40})")
SHA = re.compile(r"[0-9a-f]{40}")
ACTIVE = frozenset(("queued", "in_progress", "waiting", "requested", "pending"))
RECOVERY_MARKER = "PAPER_RECOVERY_ATTEMPT:"
# The independent cadence controller also requests the EXISTING writer. Its
# authenticated bot attempt must suppress recovery while GitHub is still
# accepting/queuing that dispatch (before a writer run is visible).
CADENCE_MARKER = "PAPER_CADENCE_ATTEMPT:"
MIN_SUCCESS_AGE = dt.timedelta(minutes=20)
# The shared monitor uses a 35-minute alert grace. Recovery needs the
# previous :20/:50 slot eligible after 15 minutes, not 35, because it is
# scheduled at :12/:42 (22 minutes after the expected writer start).
RECOVERY_GRACE_ADVANCE = dt.timedelta(minutes=20)
RETRY_INTERVAL = dt.timedelta(minutes=90)
CADENCE_RETRY_INTERVAL = dt.timedelta(minutes=45)
STALLED_QUEUE_AGE = dt.timedelta(minutes=30)
WRITER_PATH = ".github/workflows/paper-pipeline.yml"

def old_untouched_queue(item, now):
    return (item.get("status") == "queued" and item.get("conclusion") is None
            and item.get("head_branch") == "main"
            and item.get("path", "").split("@")[0] == WRITER_PATH
            and type(item.get("id")) is int and item["id"] > 0
            and isinstance(item.get("head_sha"), str) and SHA.fullmatch(item["head_sha"])
            and item.get("created_at") == item.get("updated_at")
            and now - instant(item["created_at"]) >= STALLED_QUEUE_AGE)

def exact_empty_queue_ids(payload, now):
    found = set()
    repo = os.environ["GITHUB_REPOSITORY"]
    for item in payload["workflow_runs"]:
        if old_untouched_queue(item, now):
            data = json.loads(subprocess.check_output(["gh", "api",
                f'repos/{repo}/actions/runs/{item["id"]}/jobs?per_page=100'], text=True))
            if type(data.get("total_count")) is int and data["total_count"] == 0 and data.get("jobs") == []:
                found.add(item["id"])
    return found



def decide(runs_payload, comments, ledger, ledger_commit, ledger_message, now,
           request_kind="scheduled", scan_cadence=30, empty_queue_ids=frozenset()):
    """Dispatch the existing writer for a missing schedule OR an explicit due request."""
    result = {"schema": 1, "paper_only": True, "action": "BLOCKED",
              "reason": "UNVALIDATED", "checked_at": now.astimezone(UTC).isoformat(),
              "ledger_commit": ledger_commit, "latest_run_id": None,
              "missed_matured_slots": [], "source_sha": None}

    def abstain(reason, blocked=False):
        result.update(action="BLOCKED" if blocked else "NO_DISPATCH", reason=reason)
        return result

    if request_kind not in ("scheduled", "on-demand"):
        return abstain("UNRECOGNIZED_REQUEST_KIND", True)
    if now.tzinfo is None:
        return abstain("NAIVE_CLOCK", True)
    now = now.astimezone(UTC)
    if not isinstance(runs_payload, dict) or not isinstance(runs_payload.get("workflow_runs"), list):
        return abstain("RUN_API_INVALID", True)
    if not SHA.fullmatch(ledger_commit or ""):
        return abstain("LEDGER_COMMIT_INVALID", True)
    if not isinstance(comments, list):
        return abstain("ISSUE_COMMENTS_UNAVAILABLE", True)
    try:
        state = verify(ledger, MAX_RAW_BYTES)
        if state["generation"] < 1 or not state["runs"]:
            return abstain("LEDGER_EMPTY_OR_UNVERIFIED", True)
        latest_record = state["runs"][-1]
        latest_asof = instant(latest_record["as_of"])
        if latest_asof > now + dt.timedelta(minutes=2):
            return abstain("LEDGER_FUTURE_ASOF", True)
        match = MESSAGE.fullmatch(ledger_message or "")
        if not match or match.group(2) != latest_record["source_sha"]:
            return abstain("LEDGER_COMMIT_PROVENANCE_MISMATCH", True)
        latest_id = int(match.group(1))
        result.update(latest_run_id=latest_id, source_sha=latest_record["source_sha"],
                      ledger_generation=state["generation"], ledger_as_of=latest_record["as_of"])
    except (ValueError, KeyError, TypeError, AttributeError, OverflowError) as exc:
        result["validation_error"] = str(exc)[:180]
        return abstain("LEDGER_INVALID", True)

    runs = runs_payload["workflow_runs"]
    if not runs:
        return abstain("NO_RUN_HISTORY", True)
    clean = []
    ignored_legacy_push = []
    try:
        for item in runs:
            if not isinstance(item, dict):
                return abstain("RUN_METADATA_INVALID", True)
            at = instant(item["created_at"])
            if at > now + dt.timedelta(minutes=2):
                return abstain("FUTURE_RUN_TIMESTAMP", True)
            event = item.get("event")
            # Historical authenticated owner-heartbeat scans used issue_comment.
            # Those successful/failed writer runs remain valid ledger anchors;
            # no-op issue comments are not scanner attempts.
            if (event == "issue_comment" and item.get("status") == "completed"
                    and item.get("conclusion") == "skipped"):
                continue
            if event == "push":
                # The current canonical writer is path-restricted to an
                # authenticated request-file push on main. Its active runs
                # suppress recovery, and its completed runs must reconcile
                # against the sealed ledger exactly like manual dispatches.
                valid_identity = (isinstance(item.get("head_branch"), str)
                                  and bool(item["head_branch"].strip())
                                  and type(item.get("id")) is int and item["id"] > 0
                                  and isinstance(item.get("head_sha"), str)
                                  and SHA.fullmatch(item["head_sha"]))
                completed_attempt = (item.get("status") == "completed"
                                     and item.get("conclusion") in
                                     ("success", "failure", "cancelled"))
                if (valid_identity and completed_attempt
                        and item["id"] != latest_id
                        and at < latest_asof - dt.timedelta(minutes=2)):
                    ignored_legacy_push.append(item["id"])
                    continue
                if not (valid_identity and item["head_branch"] == "main"
                        and (completed_attempt or item.get("status") in ACTIVE)):
                    result["invalid_run_id"] = item.get("id")
                    result["invalid_run_event"] = event
                    return abstain("RUN_EVENT_INVALID", True)
            elif event not in ("schedule", "workflow_dispatch", "issue_comment"):
                result["invalid_run_id"] = item.get("id")
                result["invalid_run_event"] = event
                return abstain("RUN_EVENT_INVALID", True)
            if item.get("head_branch") != "main":
                return abstain("RUN_BRANCH_NOT_MAIN", True)
            if item.get("status") not in ACTIVE and item.get("status") != "completed":
                return abstain("RUN_STATUS_INVALID", True)
            clean.append((at, item))
    except (ValueError, TypeError, KeyError, OverflowError):
        return abstain("RUN_METADATA_INVALID", True)
    result["ignored_historical_push_run_ids"] = ignored_legacy_push
    clean.sort(key=lambda pair: pair[0], reverse=True)
    # A newer sealed successful writer supersedes only untouched jobless queues.
    anchors_now = [(t, x) for t, x in clean if x.get("id") == latest_id
                   and x.get("status") == "completed" and x.get("conclusion") == "success"
                   and x.get("head_sha") == latest_record["source_sha"]
                   and latest_asof >= t - dt.timedelta(minutes=2)]
    superseded = set()
    if len(anchors_now) == 1:
        anchor_time = anchors_now[0][0]
        superseded = {x["id"] for t, x in clean if t < anchor_time
                      and x.get("id") in empty_queue_ids and old_untouched_queue(x, now)}
    result["superseded_empty_queue_run_ids"] = sorted(superseded)
    if any(x.get("status") in ACTIVE and x.get("id") not in superseded for _, x in clean):
        return abstain("SCANNER_ACTIVE_OR_QUEUED")
    completed = [(t, x) for t, x in clean if x.get("status") == "completed"]
    if not completed:
        return abstain("NO_COMPLETED_SCANNER_RUN", True)
    newest_at, newest = completed[0]
    # The sealed ledger identifies the durable writer. A later failed run may
    # have stopped before its push; a failure after its push is itself sealed.
    # Neither situation justifies a permanent retry dead end.
    anchors = [(at, item) for at, item in completed if type(item.get("id")) is int
               and item["id"] == latest_id]
    if len(anchors) != 1:
        return abstain("LEDGER_RUN_NOT_FOUND_OR_DUPLICATE", True)
    anchor_at, anchor = anchors[0]
    if anchor.get("head_sha") != latest_record["source_sha"]:
        return abstain("LEDGER_NOT_LINKED_TO_RUN_SOURCE", True)
    if anchor.get("conclusion") not in ("success", "failure"):
        return abstain("LEDGER_ANCHOR_CONCLUSION_INVALID", True)
    if latest_asof < anchor_at - dt.timedelta(minutes=2):
        return abstain("LEDGER_ASOF_BEFORE_RUN", True)
    for at, item in completed:
        if item is anchor:
            continue
        if (at < anchor_at and anchor.get("conclusion") == "success"
                and item.get("conclusion") == "startup_failure"
                and item.get("path", "").split("@")[0] == WRITER_PATH
                and type(item.get("id")) is int and item["id"] > 0
                and isinstance(item.get("head_sha"), str) and SHA.fullmatch(item["head_sha"])):
            continue
        if item.get("conclusion") not in ("success", "failure", "cancelled"):
            return abstain("RUN_CONCLUSION_INVALID", True)
        # GitHub timestamps have second resolution. Distinct runs created in
        # the same second cannot be ordered against the durable ledger anchor.
        # Never infer that an unlinked success/failure/cancellation is older.
        if at == anchor_at:
            return abstain("RUN_CREATED_AT_TIE_AMBIGUOUS", True)
        if at > anchor_at:
            # Only completed failed attempts may follow a durable anchor.
            # A newer unlinked success or ambiguous cancellation must block.
            if (item.get("conclusion") != "failure" or
                    type(item.get("id")) is not int or item["id"] <= 0 or
                    not isinstance(item.get("head_sha"), str) or
                    not SHA.fullmatch(item["head_sha"])):
                return abstain("NEWER_RUN_NOT_DURABLY_RECONCILED", True)
    result["latest_completed_run_id"] = newest.get("id")
    result["latest_completed_conclusion"] = newest.get("conclusion")
    result["durable_anchor_conclusion"] = anchor.get("conclusion")
    # Do not dispatch twice inside a still-active or recently finished scan window.
    cooldown = dt.timedelta(minutes=7) if scan_cadence == 5 else MIN_SUCCESS_AGE
    if now - max(newest_at, latest_asof) < cooldown:
        return abstain("RECENT_ATTEMPT")

    # An authenticated scan-request push is an explicit demand for a new
    # publication, NOT a missed-cron alarm. Its 20-minute cooldown and all
    # preceding active-run, provenance and remote-ledger checks still apply.
    if request_kind == "scheduled":
        slot_clock = now if scan_cadence == 5 else now + RECOVERY_GRACE_ADVANCE
        minute = 2 if scan_cadence == 5 else 20
        grace = dt.timedelta(minutes=5) if scan_cadence == 5 else dt.timedelta(minutes=35)
        matured = scheduled_slots(slot_clock, minute, scan_cadence, grace)
        if not matured:
            return abstain("INSUFFICIENT_MATURED_SLOTS")
        scheduled_successes = [x for _, x in clean if x.get("event") == "schedule"
                               and x.get("status") == "completed" and x.get("conclusion") == "success"]
        matched = matched_scheduled_slots(scheduled_successes, slot_clock, minute, scan_cadence, grace)
        if matured[0] in matched:
            return abstain("MATURED_SLOT_COVERED")
        if max(anchor_at, latest_asof) >= matured[0]:
            return abstain("DURABLE_SCAN_AFTER_MATURED_SLOT")
        result["missed_matured_slots"] = [matured[0].isoformat()]

    # Both controllers share one GitHub concurrency mutex, but a successful
    # workflow_dispatch API response can precede creation of its writer run.
    # Check BOTH bot attempt markers on this exact sealed ledger generation.
    # Never accept user-authored markers as evidence, and fail closed if a
    # trusted marker's timestamp is malformed or in the future.
    markers = (
        (RECOVERY_MARKER + ledger_commit, RETRY_INTERVAL, "RECOVERY"),
        (CADENCE_MARKER + ledger_commit, CADENCE_RETRY_INTERVAL, "CADENCE"),
    )
    for item in comments:
        if not isinstance(item, dict) or not isinstance(item.get("body"), str):
            return abstain("ISSUE_COMMENT_INVALID", True)
        actor = item.get("user")
        if (not isinstance(actor, dict) or actor.get("login") != "github-actions[bot]"
                or actor.get("id") != 41898282):
            continue
        for marker, interval, label in markers:
            if marker not in item["body"]:
                continue
            try:
                at = instant(item["created_at"])
            except (ValueError, TypeError, KeyError):
                return abstain(label + "_MARKER_TIMESTAMP_INVALID", True)
            if at > now + dt.timedelta(minutes=2):
                return abstain(label + "_MARKER_IN_FUTURE", True)
            if now - at < interval:
                return abstain(label + "_ALREADY_ATTEMPTED")
    result.update(action="DISPATCH_EXISTING_WORKFLOW",
                  reason=("ON_DEMAND_SCAN_DUE" if request_kind == "on-demand"
                          else "MATURED_SLOT_MISSED"),
                  attempt_marker=RECOVERY_MARKER + ledger_commit,
                  decision_sha256=hashlib.sha256((ledger_commit + "|" + str(latest_id) + "|" +
                  request_kind + "|" + "|".join(result["missed_matured_slots"])
                  ).encode()).hexdigest())
    return result


def main():
    p = argparse.ArgumentParser()
    for name in ("runs", "comments", "ledger", "ledger-commit", "ledger-message", "output"):
        p.add_argument("--" + name, required=True)
    p.add_argument("--request-kind", choices=("scheduled", "on-demand"), default="scheduled")
    p.add_argument("--verify-queued-jobs", action="store_true")
    args = p.parse_args()
    try:
        runs = json.loads(Path(args.runs).read_text())
        now = dt.datetime.now(UTC)
        empty = exact_empty_queue_ids(runs, now) if args.verify_queued_jobs else frozenset()
        data = decide(runs,
                      [json.loads(line) for line in Path(args.comments).read_text().splitlines() if line.strip()],
                      json.loads(Path(args.ledger).read_text()),
                      Path(args.ledger_commit).read_text().strip(),
                      Path(args.ledger_message).read_text().strip(), dt.datetime.now(UTC),
                      request_kind=args.request_kind, scan_cadence=5, empty_queue_ids=empty)
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as exc:
        data = {"schema": 1, "paper_only": True, "action": "BLOCKED",
                "reason": "EVIDENCE_READ_FAILURE", "error": str(exc)[:180],
                "checked_at": dt.datetime.now(UTC).isoformat()}
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n")
    print("PAPER_RECOVERY_DECISION " + json.dumps(data, sort_keys=True))
    if data["action"] == "BLOCKED":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
