"""Discover exact prior learning artifacts without repository-wide pagination.

Read only. Branch-scoped workflow runs are newest-first. API errors propagate;
a failed search is not evidence of an empty branch or permission to bootstrap.
"""
import argparse
import json
import os
import subprocess
from urllib.parse import urlencode

WORKFLOW = "paper-ledger-learning.yml"


def discover(api, branch, kind, current_run, *, include_current=False):
    if not branch or kind not in ("learning", "trades"):
        raise ValueError("Invalid checkpoint discovery scope")
    scope = "main" if branch == "main" else "pr"
    owner = "market-wide-shadow-learning" if kind == "learning" else "historical-trade-recovery-pilot"
    prefix = ("market-wide-learning-continuity-" + scope + "-"
              if kind == "learning" else "historical-trade-batch-")
    current_run = int(current_run)
    seen = set()
    for page in range(1, 11):
        query = urlencode(dict(branch=branch, per_page=100, page=page))
        response = api(f"actions/workflows/{WORKFLOW}/runs?{query}")
        runs = response["workflow_runs"]
        if not isinstance(runs,list) or len(runs)>100:
            raise ValueError("Malformed branch workflow inventory")
        for run in runs:
            run_id = run["id"]
            if run["head_branch"] != branch or type(run_id) is not int:
                raise ValueError("Branch workflow provenance mismatch")
            if run_id in seen:
                # Pages can shift during a concurrent publication.
                # Never re-query the same candidate.
                continue
            seen.add(run_id)
            if run_id == current_run and not include_current:
                continue
            if run.get("status") in ("queued","requested","pending","waiting"):
                continue
            name = prefix + str(run_id)
            artifacts = api(f"actions/runs/{run_id}/artifacts?" + urlencode(dict(name=name, per_page=100)))
            matches = [a for a in artifacts["artifacts"]
                       if a["name"] == name and a.get("expired") is False]
            if not matches:
                if artifacts["total_count"]>100:
                    raise ValueError("Checkpoint artifact inventory truncated")
                continue
            if len(matches)!=1:
                raise ValueError("Ambiguous checkpoint artifact")
            origin = matches[0].get("workflow_run") or {}
            # Some run-artifact API responses omit workflow_run; the exact
            # run-scoped endpoint still binds the artifact to that run.
            if origin and (origin.get("id")!=run_id or origin.get("head_branch")!=branch
                           or origin.get("head_sha")!=run["head_sha"]):
                raise ValueError("Checkpoint artifact provenance mismatch")
            jobs = api(f"actions/runs/{run_id}/jobs?per_page=100")
            owners = [j for j in jobs["jobs"] if j["name"]==owner]
            if jobs["total_count"]>100 or len(owners)>1:
                raise ValueError("Ambiguous checkpoint job inventory")
            if owners:
                j=owners[0]
                if j.get("run_id")!=run_id or j.get("head_sha")!=run["head_sha"]:
                    raise ValueError("Checkpoint owner provenance mismatch")
                if j.get("status")=="completed" and j.get("conclusion")=="success":
                    return str(run_id)
            elif kind=="learning" and scope=="pr" and run.get("status")=="completed" and run.get("conclusion")=="success":
                # Preserve the old-format PR checkpoint compatibility only.
                return str(run_id)
        if len(runs)<100:
            if response["total_count"]>len(seen):
                raise ValueError("Incomplete branch workflow search")
            return ""
    if response["total_count"]>len(seen):
        raise ValueError("Branch checkpoint search limit reached; explicit recovery required")
    return ""


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("kind",choices=("learning","trades"))
    parser.add_argument("branch")
    parser.add_argument("--include-current",action="store_true")
    args=parser.parse_args()
    repo=os.environ["GITHUB_REPOSITORY"]
    def api(path):
        return json.loads(subprocess.check_output(["gh","api",f"repos/{repo}/{path}"]))
    print(discover(api,args.branch,args.kind,os.environ["GITHUB_RUN_ID"],
                   include_current=args.include_current))


if __name__=="__main__":
    main()
