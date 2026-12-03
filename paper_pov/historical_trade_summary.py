"""Compact independently reconstructed trade evidence, excluded from strict fit.

Raw cursor artifacts remain the recovery source of truth. Reuse an earlier
summary only from a verified same-branch owner, for byte-identical cursor files
in the verified current manifest. Never turn missing coverage into negatives.
"""
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from .historical_trade_batch import SCHEMA as RAW_SCHEMA, checked_state, key_name, recover
from .shadow_learning_evidence import canonical_digest, utc_time

SCHEMA = "historical_trade_research_summary_v1"
SCOPE = "EVENT_PRIORITIZED_AND_BACKGROUND_NOT_UNBIASED"


def _sha(value):
    return isinstance(value,str) and len(value)==64 and all(c in "0123456789abcdef" for c in value)


def _manifest(directory):
    d=json.loads((Path(directory)/"manifest.json").read_text())
    if (d.get("schema")!=RAW_SCHEMA or d.get("production_applied") is not False
            or d.get("digest")!=canonical_digest({k:v for k,v in d.items() if k!="digest"})):
        raise ValueError("Invalid historical cursor manifest")
    seen=set()
    for row in d["records"]:
        if (row["key"]!=key_name(row["window"]) or row["key"] in seen
                or not _sha(row["sha256"]) or type(row["completed"]) is not bool):
            raise ValueError("Invalid historical cursor identity")
        seen.add(row["key"])
    return d


def validate_summary(d, *, run_id, branch):
    if (d.get("schema")!=SCHEMA or d.get("source_run_id")!=str(run_id)
            or not str(run_id).isdigit() or d.get("source_branch")!=branch or not branch
            or d.get("production_applied") is not False or d.get("promotion_authorized") is not False
            or d.get("source_authenticated") is not False
            or not _sha(d.get("manifest_digest"))
            or d.get("digest")!=canonical_digest({k:v for k,v in d.items() if k!="digest"})):
        raise ValueError("Invalid historical trade summary provenance/checksum")
    seen=set()
    for row in d["windows"]:
        if (row["key"]!=key_name(row["window"]) or row["key"] in seen
                or not _sha(row["cursor_file_sha256"]) or not _sha(row["cursor_state_sha256"])):
            raise ValueError("Invalid historical trade summary window")
        seen.add(row["key"])
        for item in row["labels"]:
            if not isinstance(item,list) or len(item)!=2 or type(item[1]) is not bool:
                raise ValueError("Invalid historical trade summary label")
            utc_time(item[0])
    return d


def build_summary(directory, *, run_id, branch, prior=None, prior_run_id=None, prior_directory=None):
    directory=Path(directory)
    manifest=_manifest(directory)
    previous={}
    if prior is not None:
        validate_summary(prior,run_id=prior_run_id,branch=branch)
        previous_manifest=_manifest(prior_directory)
        if previous_manifest["digest"]!=prior["manifest_digest"]:
            raise ValueError("Prior summary is not bound to retained raw manifest")
        raw={r["key"]:r for r in previous_manifest["records"] if r["completed"]}
        if set(raw)!={r["key"] for r in prior["windows"]}:
            raise ValueError("Incomplete prior summary")
        for r in prior["windows"]:
            if r["window"]!=raw[r["key"]]["window"] or r["cursor_file_sha256"]!=raw[r["key"]]["sha256"]:
                raise ValueError("Prior summary/raw cursor mismatch")
            previous[r["key"]]=r
    rows=[]
    reconstructed=reused=0
    for rec in manifest["records"]:
        if not rec["completed"]:
            continue
        old=previous.get(rec["key"])
        if old and old["cursor_file_sha256"]==rec["sha256"] and old["window"]==rec["window"]:
            path=directory/rec["key"]/"cursor-state.json.gz"
            if hashlib.sha256(path.read_bytes()).hexdigest()!=rec["sha256"]:
                raise ValueError("Reused cursor file checksum mismatch")
            rows.append(deepcopy(old))
            reused+=1
            continue
        state=checked_state(directory,rec)
        def reject_fetch(*args):
            raise ValueError("Completed window must not refetch")
        _,cohort,_=recover(*rec["window"],previous=state,max_pages=1,fetch_page=reject_fetch)
        anchors={a["prediction_id"] for a in cohort["anchors"] if a.get("feature_complete")}
        labels=[[o["label_mature_utc"],o["hit"]] for o in cohort["outcomes"]
                if o["horizon_hours"]==48 and o["prediction_id"] in anchors
                and o["coverage_complete"] and type(o["hit"]) is bool]
        rows.append({"key":rec["key"],"window":rec["window"],"cursor_file_sha256":rec["sha256"],
                     "cursor_state_sha256":state["digest"],"labels":labels})
        reconstructed+=1
    result={"schema":SCHEMA,"source_run_id":str(run_id),"source_branch":branch,
            "manifest_digest":manifest["digest"],"windows":rows,"source_authenticated":False,
            "production_applied":False,"promotion_authorized":False}
    result["digest"]=canonical_digest(result)
    validate_summary(result,run_id=run_id,branch=branch)
    print("HISTORICAL_TRADE_SUMMARY",json.dumps({"windows":len(rows),"reconstructed":reconstructed,
          "reused":reused,"digest":result["digest"]},sort_keys=True),flush=True)
    return result


def research_at_cutoff(summary, cutoff, *, run_id, branch):
    validate_summary(summary,run_id=run_id,branch=branch)
    receipts=[]
    count=positives=0
    for row in summary["windows"]:
        receipts.append({"window":row["window"],"cursor_state_sha256":row["cursor_state_sha256"],
                         "sampling_scope":SCOPE})
        for mature,hit in row["labels"]:
            if utc_time(mature)<=cutoff:
                count+=1
                positives+=int(hit)
    return receipts,count,positives


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--directory",type=Path)
    p.add_argument("--output",type=Path)
    p.add_argument("--run",required=True)
    p.add_argument("--branch",required=True)
    p.add_argument("--prior",type=Path)
    p.add_argument("--prior-directory",type=Path)
    p.add_argument("--prior-run")
    p.add_argument("--verify",type=Path)
    a=p.parse_args()
    if a.verify:
        validate_summary(json.loads(a.verify.read_text()),run_id=a.run,branch=a.branch)
        return
    prior=json.loads(a.prior.read_text()) if a.prior else None
    result=build_summary(a.directory,run_id=a.run,branch=a.branch,prior=prior,
                         prior_run_id=a.prior_run,prior_directory=a.prior_directory)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,sort_keys=True,separators=(",",":"))+"\n")


if __name__=="__main__":
    main()
