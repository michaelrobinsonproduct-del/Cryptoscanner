"""Recovery controller failure-injection contracts: never dispatch on ambiguity."""
import datetime as dt
import hashlib
import unittest
from pathlib import Path

from paper_pov.monitor import UTC
from paper_pov.ledger import seal
from paper_pov.recovery import decide, RECOVERY_MARKER
from paper_pov.test_monitor import fixture, run, SHA

NOW = dt.datetime(2026, 10, 31, 23, 27, tzinfo=UTC)
COMMIT = "d" * 40
MESSAGE = "paper: immutable scan 123 source " + SHA
BOT = {"login": "github-actions[bot]", "id": 41898282}


def scan(run_id=123, when="2026-10-31T20:10:00Z", **kwargs):
    return dict(run(run_id, when, **kwargs), head_branch="main")


def decision(runs=None, comments=None, ledger=None, now=NOW, commit=COMMIT, message=MESSAGE,
             request_kind="scheduled", scan_cadence=30):
    if runs is None:
        runs = [scan()]
    if comments is None:
        comments = []
    if ledger is None:
        ledger = fixture()
    return decide({"workflow_runs": runs}, comments, ledger, commit, message, now,
                  request_kind=request_kind, scan_cadence=scan_cadence)


class RecoveryTests(unittest.TestCase):
    def test_five_minute_production_recovers_stale_publication(self):
        d = decision(now=dt.datetime(2026, 10, 31, 20, 19, tzinfo=UTC), scan_cadence=5)
        self.assertEqual((d["action"], d["reason"]), ("DISPATCH_EXISTING_WORKFLOW", "MATURED_SLOT_MISSED"))
        self.assertEqual(d["missed_matured_slots"], ["2026-10-31T20:12:00+00:00"])
        d = decision(now=dt.datetime(2026, 10, 31, 20, 16, tzinfo=UTC), scan_cadence=5)
        self.assertEqual(d["reason"], "RECENT_ATTEMPT")

    def test_one_matured_slot_and_verified_ledger_permit_same_workflow_request(self):
        d = decision()
        self.assertEqual(d["action"], "DISPATCH_EXISTING_WORKFLOW")
        self.assertEqual(d["reason"], "MATURED_SLOT_MISSED")
        self.assertEqual(d["latest_run_id"], 123)
        self.assertEqual(d["ledger_generation"], 1)
        self.assertEqual(len(d["missed_matured_slots"]), 1)
        self.assertEqual(d["attempt_marker"], RECOVERY_MARKER + COMMIT)

    def test_one_matured_missed_slot_recovers_with_15_minute_grace(self):
        d = decision(now=dt.datetime(2026, 10, 31, 21, 27, tzinfo=UTC))
        self.assertEqual((d["action"], d["reason"]),
                         ("DISPATCH_EXISTING_WORKFLOW", "MATURED_SLOT_MISSED"))
        self.assertEqual(d["missed_matured_slots"], ["2026-10-31T20:50:00+00:00"])

    def test_recovery_at_42_detects_same_hour_20_missed_slot(self):
        d = decision(now=dt.datetime(2026, 10, 31, 21, 42, tzinfo=UTC))
        self.assertEqual((d["action"], d["reason"]),
                         ("DISPATCH_EXISTING_WORKFLOW", "MATURED_SLOT_MISSED"))
        self.assertEqual(d["missed_matured_slots"], ["2026-10-31T21:20:00+00:00"])

    def test_recovery_at_12_detects_previous_hour_50_missed_slot(self):
        d = decision(now=dt.datetime(2026, 10, 31, 21, 12, tzinfo=UTC))
        self.assertEqual((d["action"], d["reason"]),
                         ("DISPATCH_EXISTING_WORKFLOW", "MATURED_SLOT_MISSED"))
        self.assertEqual(d["missed_matured_slots"], ["2026-10-31T20:50:00+00:00"])

    def test_newer_durable_manual_success_prevents_redundant_recovery(self):
        # At 21:13, the 20:50 slot is not mature; the latest matured slot
        # is 20:20, followed by this verified 20:21 recovery scan.
        state = fixture()
        asof = "2026-10-31T20:22:00+00:00"
        state["runs"][0]["as_of"] = asof
        state["predictions"][0]["as_of"] = asof
        state["predictions"][0]["prediction_id"] = hashlib.sha256(
            ("paper-v1|" + asof + "|" + state["predictions"][0]["pair"]).encode()).hexdigest()
        state["observations"][0]["at"] = "2026-10-31T20:21:50+00:00"
        d = decision(runs=[scan(123, "2026-10-31T20:21:00Z", event="workflow_dispatch")],
                     ledger=seal(state),
                     now=dt.datetime(2026, 10, 31, 20, 43, tzinfo=UTC))
        self.assertEqual((d["action"], d["reason"]),
                         ("NO_DISPATCH", "DURABLE_SCAN_AFTER_MATURED_SLOT"))

    def test_on_demand_request_bypasses_false_missed_cron_veto(self):
        # Actual failure pattern: durable scan after the last matured cron
        # but now 21 minutes old, due for the next half-hour report.
        state = fixture()
        asof = "2026-10-31T20:22:00+00:00"
        state["runs"][0]["as_of"] = asof
        state["predictions"][0]["as_of"] = asof
        state["predictions"][0]["prediction_id"] = hashlib.sha256(
            ("paper-v1|" + asof + "|" + state["predictions"][0]["pair"]).encode()).hexdigest()
        state["observations"][0]["at"] = "2026-10-31T20:21:50+00:00"
        runs = [scan(123, "2026-10-31T20:21:00Z", event="workflow_dispatch")]
        now = dt.datetime(2026, 10, 31, 20, 43, tzinfo=UTC)
        self.assertEqual(decision(runs=runs, ledger=seal(state), now=now)["reason"],
                         "DURABLE_SCAN_AFTER_MATURED_SLOT")
        requested = decision(runs=runs, ledger=seal(state), now=now,
                             request_kind="on-demand")
        self.assertEqual((requested["action"], requested["reason"]),
                         ("DISPATCH_EXISTING_WORKFLOW", "ON_DEMAND_SCAN_DUE"))
        self.assertEqual(requested["missed_matured_slots"], [])

    def test_on_demand_reuses_existing_safety_and_cooldown(self):
        recent = decision(now=dt.datetime(2026, 10, 31, 20, 28, tzinfo=UTC),
                          request_kind="on-demand")
        self.assertEqual((recent["action"], recent["reason"]),
                         ("NO_DISPATCH", "RECENT_ATTEMPT"))
        due = decision(now=dt.datetime(2026, 10, 31, 20, 35, tzinfo=UTC),
                       request_kind="on-demand")
        self.assertEqual((due["action"], due["reason"]),
                         ("DISPATCH_EXISTING_WORKFLOW", "ON_DEMAND_SCAN_DUE"))
        active = decision(runs=[scan(status="in_progress", conclusion=None)],
                          request_kind="on-demand")
        self.assertEqual((active["action"], active["reason"]),
                         ("NO_DISPATCH", "SCANNER_ACTIVE_OR_QUEUED"))
        unlinked = decision(runs=[scan(), scan(124, "2026-10-31T22:10:00Z")],
                            request_kind="on-demand")
        self.assertEqual((unlinked["action"], unlinked["reason"]),
                         ("BLOCKED", "NEWER_RUN_NOT_DURABLY_RECONCILED"))
        self.assertEqual(decision(request_kind="not-authorized")["action"], "BLOCKED")

    def test_scheduled_success_covers_matured_slot(self):
        state = fixture()
        asof = "2026-10-31T20:22:00+00:00"
        state["runs"][0]["as_of"] = asof
        state["predictions"][0]["as_of"] = asof
        state["predictions"][0]["prediction_id"] = hashlib.sha256(
            ("paper-v1|" + asof + "|" + state["predictions"][0]["pair"]).encode()).hexdigest()
        state["observations"][0]["at"] = "2026-10-31T20:21:50+00:00"
        d = decision(runs=[scan(123, "2026-10-31T20:21:00Z")], ledger=seal(state),
                     now=dt.datetime(2026, 10, 31, 20, 43, tzinfo=UTC))
        self.assertEqual((d["action"], d["reason"]),
                         ("NO_DISPATCH", "MATURED_SLOT_COVERED"))

    def test_recent_success_does_not_dispatch(self):
        d = decision(now=dt.datetime(2026, 10, 31, 20, 28, tzinfo=UTC))
        self.assertEqual((d["action"], d["reason"]), ("NO_DISPATCH", "RECENT_ATTEMPT"))

    def test_delayed_scan_asof_prevents_premature_retry(self):
        # Run started 20:35, then produced immutable market data at 20:50.
        # At 21:08, run creation is 33m old but market scan only 18m old.
        state = fixture()
        asof = "2026-10-31T20:50:00+00:00"
        state["runs"][0]["as_of"] = asof
        state["predictions"][0]["as_of"] = asof
        state["predictions"][0]["prediction_id"] = hashlib.sha256(
            ("paper-v1|" + asof + "|" + state["predictions"][0]["pair"]).encode()
        ).hexdigest()
        state["observations"][0]["at"] = "2026-10-31T20:49:50+00:00"
        d = decision(runs=[scan(123, "2026-10-31T20:35:00Z")],
                     ledger=seal(state),
                     now=dt.datetime(2026, 10, 31, 21, 8, tzinfo=UTC))
        self.assertEqual((d["action"], d["reason"]),
                         ("NO_DISPATCH", "RECENT_ATTEMPT"))

    def test_queued_or_running_existing_writer_prevents_dispatch(self):
        for status in ("queued", "in_progress", "waiting", "requested", "pending"):
            with self.subTest(status=status):
                d = decision(runs=[scan(), scan(124, "2026-10-31T23:20:00Z",
                                              status=status, conclusion=None)])
                self.assertEqual((d["action"], d["reason"]), ("NO_DISPATCH", "SCANNER_ACTIVE_OR_QUEUED"))

    def test_superseded_empty_untouched_queue_and_startup_failure(self):
        old = dict(scan(120, "2026-10-31T18:00:00Z", status="queued", conclusion=None),
                   updated_at="2026-10-31T18:00:00Z", path=".github/workflows/paper-pipeline.yml", event="workflow_dispatch")
        startup = dict(scan(121, "2026-10-31T18:01:00Z", conclusion="startup_failure"),
                       path=".github/workflows/paper-pipeline.yml", event="workflow_dispatch")
        def check(items, empty):
            return decide({"workflow_runs": items}, [], fixture(), COMMIT, MESSAGE, NOW,
                          scan_cadence=5, empty_queue_ids=empty)
        d = check([scan(), old, startup], {120})
        self.assertEqual(d["action"], "DISPATCH_EXISTING_WORKFLOW")
        self.assertEqual(d["superseded_empty_queue_run_ids"], [120])
        for changed, empty in [(old, set()), (dict(old, status="in_progress"), {120}),
                               (dict(old, updated_at="2026-10-31T18:02:00Z"), {120}),
                               (dict(old, created_at="2026-10-31T22:00:00Z", updated_at="2026-10-31T22:00:00Z"), {120})]:
            self.assertEqual(check([scan(), changed, startup], empty)["reason"], "SCANNER_ACTIVE_OR_QUEUED")
        self.assertEqual(check([scan(conclusion="failure"), old], {120})["reason"], "SCANNER_ACTIVE_OR_QUEUED")
        self.assertEqual(check([scan(), dict(startup, created_at="2026-10-31T22:00:00Z")], set())["action"], "BLOCKED")

    def test_failed_before_ledger_write_can_recover_after_cooldown(self):
        d = decision(runs=[scan(), scan(124, "2026-10-31T22:10:00Z", conclusion="failure")])
        self.assertEqual((d["action"], d["reason"]), ("DISPATCH_EXISTING_WORKFLOW", "MATURED_SLOT_MISSED"))
        self.assertEqual(d["latest_run_id"], 123)
        self.assertEqual(d["latest_completed_run_id"], 124)
        self.assertEqual(d["latest_completed_conclusion"], "failure")

    def test_recent_failed_attempt_must_cool_down(self):
        d = decision(runs=[scan(), scan(124, "2026-10-31T23:12:00Z", conclusion="failure")])
        self.assertEqual((d["action"], d["reason"]), ("NO_DISPATCH", "RECENT_ATTEMPT"))

    def test_failed_after_ledger_push_is_durable_anchor(self):
        # GitHub reports failure after remote ledger push (e.g. artifact
        # publishing failed). Sealed ledger links that failed run exactly.
        d = decision(runs=[scan(conclusion="failure")])
        self.assertEqual((d["action"], d["reason"]), ("DISPATCH_EXISTING_WORKFLOW", "MATURED_SLOT_MISSED"))
        self.assertEqual(d["durable_anchor_conclusion"], "failure")

    def test_recent_durable_failed_run_suppresses_duplicate_scan(self):
        d = decision(runs=[scan(conclusion="failure")],
                     now=dt.datetime(2026, 10, 31, 20, 28, tzinfo=UTC))
        self.assertEqual((d["action"], d["reason"]), ("NO_DISPATCH", "RECENT_ATTEMPT"))

    def test_cancelled_or_ambiguous_newer_run_blocks(self):
        for conclusion in ("cancelled", None, "skipped", "timed_out"):
            with self.subTest(conclusion=conclusion):
                d = decision(runs=[scan(), scan(124, "2026-10-31T22:10:00Z", conclusion=conclusion)])
                self.assertEqual(d["action"], "BLOCKED")

    def test_newer_failed_run_requires_valid_source_identity(self):
        for bad in (None, "not-a-sha", ""):
            with self.subTest(bad=bad):
                d = decision(runs=[scan(), dict(scan(124, "2026-10-31T22:10:00Z",
                                                   conclusion="failure"), head_sha=bad)])
                self.assertEqual((d["action"], d["reason"]),
                                 ("BLOCKED", "NEWER_RUN_NOT_DURABLY_RECONCILED"))

    def test_multiple_old_failed_attempts_bounded_by_latest_attempt(self):
        d = decision(runs=[scan(), scan(124, "2026-10-31T21:00:00Z", conclusion="failure"),
                           scan(125, "2026-10-31T22:10:00Z", conclusion="failure")])
        self.assertEqual(d["action"], "DISPATCH_EXISTING_WORKFLOW")

    def test_newer_failed_attempt_with_corrupt_ledger_still_blocks(self):
        state = fixture()
        state["predictions"][0]["price"] = 999.0
        d = decision(runs=[scan(), scan(124, "2026-10-31T22:10:00Z", conclusion="failure")],
                     ledger=state)
        self.assertEqual((d["action"], d["reason"]), ("BLOCKED", "LEDGER_INVALID"))

    def test_distinct_equal_second_run_cannot_be_ordered_against_durable_anchor(self):
        # GitHub created_at timestamps have only second precision. A separate
        # run with the anchor's timestamp is NOT proof it predates the anchor.
        for conclusion in ("success", "failure", "cancelled"):
            with self.subTest(conclusion=conclusion):
                other = scan(124, "2026-10-31T20:10:00Z", conclusion=conclusion)
                d = decision(runs=[scan(), other])
                self.assertEqual((d["action"], d["reason"]),
                                 ("BLOCKED", "RUN_CREATED_AT_TIE_AMBIGUOUS"))

    def test_newer_success_without_ledger_readback_blocks(self):
        d = decision(runs=[scan(), scan(124, "2026-10-31T22:10:00Z")])
        self.assertEqual((d["action"], d["reason"]), ("BLOCKED", "NEWER_RUN_NOT_DURABLY_RECONCILED"))

    def test_same_ledger_recent_recovery_attempt_prevents_duplicate(self):
        d = decision(comments=[{"body": "<!-- " + RECOVERY_MARKER + COMMIT + " -->",
                                "created_at": "2026-10-31T23:15:00Z", "user": BOT}])
        self.assertEqual((d["action"], d["reason"]), ("NO_DISPATCH", "RECOVERY_ALREADY_ATTEMPTED"))

    def test_old_attempt_permits_bounded_retry(self):
        d = decision(comments=[{"body": RECOVERY_MARKER + COMMIT,
                                "created_at": "2026-10-31T21:00:00Z", "user": BOT}])
        self.assertEqual(d["action"], "DISPATCH_EXISTING_WORKFLOW")

    def test_malformed_recovery_marker_fails_closed(self):
        d = decision(comments=[{"body": RECOVERY_MARKER + COMMIT,
                                "created_at": "not-a-date", "user": BOT}])
        self.assertEqual((d["action"], d["reason"]), ("BLOCKED", "RECOVERY_MARKER_TIMESTAMP_INVALID"))

    def test_public_comment_cannot_spoof_recovery_attempt(self):
        for actor in (None, {"login": "github-actions[bot]", "id": 999},
                      {"login": "attacker", "id": 41898282}):
            with self.subTest(actor=actor):
                d = decision(comments=[{"body": RECOVERY_MARKER + COMMIT,
                                        "created_at": "not-a-date", "user": actor}])
                self.assertEqual(d["action"], "DISPATCH_EXISTING_WORKFLOW")

    def test_missing_issue_comments_fails_closed(self):
        self.assertEqual(decision(comments="missing")["action"], "BLOCKED")

    def test_corrupt_ledger_fails_closed(self):
        state = fixture()
        state["predictions"][0]["price"] = 999.0
        d = decision(ledger=state)
        self.assertEqual((d["action"], d["reason"]), ("BLOCKED", "LEDGER_INVALID"))

    def test_source_mismatch_fails_closed(self):
        d = decision(message="paper: immutable scan 123 source " + "f"*40)
        self.assertEqual((d["action"], d["reason"]), ("BLOCKED", "LEDGER_COMMIT_PROVENANCE_MISMATCH"))

    def test_source_run_mismatch_fails_closed(self):
        d = decision(runs=[dict(scan(), head_sha="f"*40)])
        self.assertEqual((d["action"], d["reason"]), ("BLOCKED", "LEDGER_NOT_LINKED_TO_RUN_SOURCE"))

    def test_historical_issue_comment_writer_and_skipped_noop(self):
        writer = dict(scan(), event="issue_comment")
        skipped = dict(scan(124, "2026-10-31T22:00:00Z", conclusion="skipped"), event="issue_comment")
        self.assertEqual(decision(runs=[writer])["action"], "DISPATCH_EXISTING_WORKFLOW")
        self.assertEqual(decision(runs=[writer, skipped])["action"], "DISPATCH_EXISTING_WORKFLOW")

    def test_historical_completed_push_ci_is_not_a_scanner_run(self):
        # GitHub's real workflow history contains five old push-triggered CI
        # runs and later successful schedule runs. Legacy CI must not block
        # recovery when a newer immutable scheduled scan anchors the ledger.
        legacy = dict(scan(122, "2026-10-31T18:00:00Z"), event="push")
        feature_ci = dict(scan(121, "2026-10-31T15:17:35Z"), event="push",
                          head_branch="proof-of-value-paper-20261031")
        d = decision(runs=[legacy, feature_ci, scan()])
        self.assertEqual(d["action"], "DISPATCH_EXISTING_WORKFLOW")
        self.assertEqual(d["latest_run_id"], 123)
        self.assertEqual(d["ignored_historical_push_run_ids"], [122, 121])
        self.assertEqual(len(d["missed_matured_slots"]), 1)

    def test_untrusted_push_events_never_enable_recovery(self):
        variants = [
            dict(scan(122, "2026-10-31T18:00:00Z"), event="push", head_branch="dev", status="in_progress", conclusion=None),
            dict(scan(124, "2026-10-31T22:00:00Z"), event="push", head_branch="dev"),
            dict(scan(122, "2026-10-31T18:00:00Z"), event="push", head_branch=None),
            dict(scan(122, "2026-10-31T18:00:00Z"), event="pull_request"),
            dict(scan(122, "2026-10-31T18:00:00Z"), event="push", conclusion=None),
            dict(scan(122, "2026-10-31T18:00:00Z"), event="push", id=None),
            dict(scan(122, "2026-10-31T18:00:00Z"), event="push", head_sha="bad"),
        ]
        for item in variants:
            with self.subTest(item=item):
                d = decision(runs=[scan(), item])
                self.assertEqual((d["action"], d["reason"]), ("BLOCKED", "RUN_EVENT_INVALID"))

    def test_direct_request_writer_is_recognized_without_duplicate_dispatch(self):
        active = dict(scan(124, "2026-10-31T23:20:00Z"),
                      event="push", status="in_progress", conclusion=None)
        d = decision(runs=[scan(), active])
        self.assertEqual((d["action"], d["reason"]),
                         ("NO_DISPATCH", "SCANNER_ACTIVE_OR_QUEUED"))
        anchor = dict(scan(), event="push")
        d = decision(runs=[anchor])
        self.assertEqual(d["action"], "DISPATCH_EXISTING_WORKFLOW")
        # A valid writer identity is not proof of a durable publication.
        newer = dict(scan(124, "2026-10-31T22:00:00Z"), event="push")
        d = decision(runs=[anchor, newer])
        self.assertEqual((d["action"], d["reason"]),
                         ("BLOCKED", "NEWER_RUN_NOT_DURABLY_RECONCILED"))

    def test_historical_push_malformed_or_future_timestamp_fails_closed(self):
        for when in ("not-a-date", "2026-11-02T23:00:00Z"):
            with self.subTest(when=when):
                d = decision(runs=[scan(), dict(scan(122, when), event="push")])
                self.assertEqual(d["action"], "BLOCKED")

    def test_non_main_branch_or_invalid_event_fails_closed(self):
        for item in (dict(scan(), head_branch="dev"), dict(scan(), event="pull_request")):
            self.assertEqual(decision(runs=[item])["action"], "BLOCKED")

    def test_missing_main_branch_fails_closed(self):
        for branch in (None, ""):
            with self.subTest(branch=branch):
                d = decision(runs=[dict(scan(), head_branch=branch)])
                self.assertEqual((d["action"], d["reason"]), ("BLOCKED", "RUN_BRANCH_NOT_MAIN"))

    def test_unknown_or_missing_run_status_fails_closed(self):
        for status in (None, "unknown", "startup_failure"):
            with self.subTest(status=status):
                newer = scan(124, "2026-10-31T23:20:00Z", status=status, conclusion=None)
                d = decision(runs=[scan(), newer])
                self.assertEqual((d["action"], d["reason"]), ("BLOCKED", "RUN_STATUS_INVALID"))

    def test_missing_run_api_fails_closed(self):
        self.assertEqual(decide({"error": "rate limited"}, [], fixture(), COMMIT, MESSAGE, NOW)["action"], "BLOCKED")

    def test_missing_run_history_fails_closed(self):
        self.assertEqual(decision(runs=[])["action"], "BLOCKED")

    def test_future_timestamp_fails_closed(self):
        self.assertEqual(decision(runs=[scan(123, "2026-11-01T23:00:00Z")])["action"], "BLOCKED")

    def test_no_false_exchange_freshness_or_predictive_claims(self):
        code = Path("paper_pov/recovery.py").read_text()
        self.assertNotIn("git push", code)
        self.assertNotIn("production_applied = True", code)
        self.assertNotIn("railway", code.lower())

    def test_workflow_only_dispatches_existing_single_writer_and_has_cas(self):
        workflow = Path(".github/workflows/paper-recovery.yml").read_text()
        self.assertIn("actions/workflows/paper-pipeline.yml/dispatches", workflow)
        self.assertEqual(workflow.count("actions/workflows/paper-pipeline.yml/dispatches"), 1)
        self.assertIn("public-paper-recovery-controller", workflow)
        self.assertIn("cancel-in-progress: false", workflow)
        self.assertIn("PAPER_RECOVERY_LEDGER_MOVED_ABORT", workflow)
        self.assertIn("python -m paper_pov.segmented_repository export-git", workflow)
        self.assertNotIn("--full-replay", workflow)
        self.assertIn("refs/heads/paper-proof-ledger:refs/remotes/origin/paper-proof-ledger", workflow)
        self.assertIn("PAPER_RECOVERY_RECHECK_ABORT", workflow)
        self.assertIn("PAPER_RECOVERY_MAIN_CHANGED_ABORT", workflow)
        self.assertNotIn('-X POST "repos/$GITHUB_REPOSITORY/issues/34/comments"', workflow)
        self.assertNotIn("issues/34/comments", workflow)
        self.assertIn(": > /tmp/paper-recovery-comments.ndjson", workflow)
        self.assertIn(": > /tmp/paper-recovery-comments-recheck.ndjson", workflow)
        self.assertIn("PAPER_RECOVERY_RUNS_CHANGED_ABORT", workflow)
        # A stale run/ledger/main state must abort BEFORE writing a 90-minute
        # recheck the runs and ledger before dispatch, without issue writes.
        self.assertIn("PAPER_RECOVERY_PREMARKER_RUNS_CHANGED_ABORT", workflow)
        self.assertIn("PAPER_RECOVERY_PREMARKER_LEDGER_MOVED_ABORT", workflow)
        self.assertIn("PAPER_RECOVERY_PREMARKER_MAIN_CHANGED_ABORT", workflow)
        self.assertLess(workflow.index("/tmp/paper-recovery-runs-premarker.json"),
                        workflow.index("/tmp/paper-recovery-runs-final.json"))
        # Only the dedicated recovery schedule/manual path may request a retry;
        # monitor/audit completion must not spawn another independent controller.
        self.assertNotIn("workflow_run:", workflow)
        self.assertIn("cron: '4,9,14,19,24,29,34,39,44,49,54,59 * * * *'", workflow)
        self.assertNotIn("\n  push:", workflow)
        self.assertIn("PAPER_RECOVERY_REQUEST_KIND: scheduled", workflow)
        self.assertEqual(workflow.count('--request-kind "$PAPER_RECOVERY_REQUEST_KIND"'), 2)
        pipeline = Path(".github/workflows/paper-pipeline.yml").read_text()
        self.assertIn("\n  push:", pipeline)
        self.assertIn("'.github/paper-scan-request.txt'", pipeline)
        self.assertIn("PAPER_PUSH_REQUEST_VERIFIED", pipeline)
        self.assertEqual(workflow.count("actions/workflows/paper-pipeline.yml/dispatches"), 1)
        self.assertNotIn("git push", workflow)
        self.assertNotIn("railway", workflow.lower())


if __name__ == "__main__":
    unittest.main()
