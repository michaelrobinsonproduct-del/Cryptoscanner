"""Replay actual archived rebuild-v2 alerts; read-only, no production changes.

The retained scanner payload has raw ticker scores, spread, price and bid,
but lacks all-market candle features and original individual trade/depth
responses. Never substitute this comparison for an exact current-scanner replay.
"""
import argparse
from bisect import bisect_right, bisect_left
from collections import defaultdict
from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
from pathlib import Path
import sqlite3

HORIZONS = (1, 6, 24, 48)
THRESHOLDS = (5, 10, 15, 20, 30)
GAP = timedelta(minutes=45)
K = 5
SOURCE = "5c5505fe1637f78feb5679386b784f701112e76f"

def stamp(s):
    t = datetime.fromisoformat(s.replace("Z", "+00:00"))
    if t.tzinfo is None:
        raise ValueError("naive observation timestamp")
    return t.astimezone(timezone.utc)

def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)

def load_history(path):
    con = sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    try:
        if con.execute("PRAGMA quick_check").fetchone()[0] != "ok":
            raise ValueError("invalid source database")
        rows = con.execute("SELECT id,created_at,payload FROM runs WHERE health='COMPLETE' ORDER BY created_at,id")
        for rid, at, payload in rows:
            j = json.loads(payload)
            if j.get("health") != "COMPLETE" or stamp(j["completed_at"]) != stamp(at):
                raise ValueError("historical scan identity mismatch")
            yield rid, stamp(at), j
    finally:
        con.close()

def prepare(rows):
    timelines = defaultdict(list)
    scans = []
    for rid, at, report in rows:
        if scans and at <= scans[-1][1]:
            raise ValueError("non-increasing scan times")
        quotes = {}
        for q in report.get("market_quotes", []):
            pair = q.get("pair")
            if not isinstance(pair, str) or pair in quotes:
                raise ValueError("duplicate or invalid pair")
            if not all(num(q.get(k)) for k in ("price", "bid", "score", "spread_bps", "move24_pct")):
                continue
            if min(q["price"], q["bid"]) <= 0 or q["spread_bps"] < 0:
                continue
            quotes[pair] = q
            timelines[pair].append((at, q["bid"], q["price"]))
        watch = [w["pair"] for w in report.get("watch", [])]
        if len(watch) != len(set(watch)):
            raise ValueError("duplicate original watch")
        scans.append((rid, at, quotes, watch, report.get("engine")))
    return scans, {p: ([x[0] for x in v], v) for p,v in timelines.items()}

def select(at, quotes, original_watch, timelines):
    # Original recorded ordering; do not reconstruct old confirmations.
    original = [p for p in original_watch[:K] if p in quotes]
    eligible = [q for q in quotes.values() if q["spread_bps"] <= 40]
    gate = sorted((q for q in eligible if q["score"] >= 35 and .5 <= q["move24_pct"] <= 12),
                  key=lambda q:(-q["score"],q["pair"]))
    ungated = sorted(eligible,key=lambda q:(-q["score"],q["pair"]))
    early = []
    for q in eligible:
        times, history = timelines[q["pair"]]
        i = bisect_right(times, at-timedelta(minutes=30))-1
        if i < 0 or times[i] < at-timedelta(minutes=90):
            continue
        change = 100*(q["price"]/history[i][2]-1)
        # Frozen research hypothesis; not the live challenger or a trained model.
        if abs(change) <= 3:
            early.append((q["score"]+max(0,change)*5, q["pair"]))
    early.sort(key=lambda x:(-x[0],x[1]))
    return {"actual_old_watch":original,"old_raw_gate":[q["pair"] for q in gate[:K]],
            "no_utc_gate_raw_score":[q["pair"] for q in ungated[:K]],
            "quiet_sampled_research":[p for _,p in early[:K]]}

def outcome(at, entry, timeline, h, latest):
    target = at+timedelta(hours=h)
    if target > latest:
        return None
    times, values = timeline
    first = bisect_right(times, at)
    end = bisect_right(times, target)
    future = values[first:end]
    if not future:
        return {"complete":False,"peak":None,"drawdown":None,"first_cross":{}}
    points = [at]+[r[0] for r in future]+[target]
    complete = all(b-a <= GAP for a,b in zip(points,points[1:]))
    returns = [(t,100*(bid/entry-1)) for t,bid,_ in future]
    peak = max(v for _,v in returns)
    first_cross = {k:next((t for t,v in returns if v>=k),None) for k in THRESHOLDS}
    return {"complete":complete,"peak":peak,"drawdown":min(0,min(v for _,v in returns)),
            "first_cross":first_cross}

def summarize(scans,timelines):
    if not scans:
        raise ValueError("empty archive")
    latest=scans[-1][1]
    names=("actual_old_watch","old_raw_gate","no_utc_gate_raw_score","quiet_sampled_research")
    result={}
    for h in HORIZONS:
        metrics={n:{str(k):{"selected":0,"complete_hits":0,"complete_misses":0,
                         "partial_observed_hits":0,"unknown":0,"paired_hits":0,
                         "paired_misses":0,"cooldown_hits":0,"lead_hours_sum":0.0,
                         "drawdown_sum":0.0,"drawdown_count":0}
                    for k in THRESHOLDS} for n in names}
        last_hit={}
        batches=paired=0
        for rid,at,quotes,watch,engine in scans:
            if at+timedelta(hours=h)>latest:
                continue
            picks=select(at,quotes,watch,timelines)
            if any(len(picks[n])!=K for n in names):
                continue
            batches+=1
            labels={p:outcome(at,quotes[p]["price"],timelines[p],h,latest)
                    for p in {p for v in picks.values() for p in v}}
            common=all(v and v["complete"] for v in labels.values())
            paired+=int(common)
            for n in names:
                for p in picks[n]:
                    v=labels[p]
                    for k in THRESHOLDS:
                        m=metrics[n][str(k)]
                        m["selected"]+=1
                        hit=v is not None and v["peak"] is not None and v["peak"]>=k
                        if v and v["complete"]:
                            m["complete_hits" if hit else "complete_misses"]+=1
                            m["drawdown_sum"]+=v["drawdown"]
                            m["drawdown_count"]+=1
                        else:
                            m["partial_observed_hits" if hit else "unknown"]+=1
                        if common:
                            m["paired_hits" if hit else "paired_misses"]+=1
                        if hit and v["complete"]:
                            key=(n,p,k)
                            cross=v["first_cross"][k]
                            if key not in last_hit or at>=last_hit[key]+timedelta(hours=48):
                                last_hit[key]=at
                                m["cooldown_hits"]+=1
                                m["lead_hours_sum"]+=(cross-at).total_seconds()/3600
        for group in metrics.values():
            for m in group.values():
                m["paired_precision"]=m["paired_hits"]/(paired*K) if paired else None
                m["observed_hit_lower_bound"]=(m["complete_hits"]+m["partial_observed_hits"])/m["selected"] if m["selected"] else None
                m["mean_sampled_drawdown_pct"]=m.pop("drawdown_sum")/m["drawdown_count"] if m["drawdown_count"] else None
                m["mean_first_observed_cross_hours"]=m.pop("lead_hours_sum")/m["cooldown_hits"] if m["cooldown_hits"] else None
        result[str(h)]={"equal_budget_batches":batches,"common_complete_batches":paired,"metrics":metrics}
    return {"schema":"actual_legacy_alert_replay_v1","source_history_commit":SOURCE,
            "scan_count":len(scans),"first":scans[0][1].isoformat(),"last":latest.isoformat(),
            "observed_pairs":len(timelines),"engines":sorted({str(s[4]) for s in scans}),
            "top_k":K,"max_gap_minutes":45,"by_horizon":result,
            "scope":"Frozen descriptive replay of actual old alerts vs raw-score counterfactuals on the same old snapshots; no fitted model, not out-of-sample proof",
            "limitations":["No exact current challenger replay: all-market historical 5m candles and trade/depth responses not retained in this source",
                           "Sampled future bids vs entry last price; not executable fills or continuous highs",
                           "Cooldown hits are deduplicated alert proxies, not independently identified surge episodes",
                           "No causal claim, no calibration or production promotion"],
            "measured_lift_verified":False,"production_applied":False,"buy_approved":False}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("history",type=Path)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    scans,timelines=prepare(load_history(a.history))
    result=summarize(scans,timelines)
    with a.history.open("rb") as f:
        result["source_database_sha256"]=hashlib.file_digest(f,"sha256").hexdigest()
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps({"source":result["source_database_sha256"],"scans":result["scan_count"],
                      "pairs":result["observed_pairs"],"first":result["first"],"last":result["last"],
                      "metrics":{h:{"batches":v["equal_budget_batches"],"paired":v["common_complete_batches"],
                      "models":{n:{k:{z:m[z] for z in ("selected","complete_hits","partial_observed_hits","unknown","paired_hits","cooldown_hits")}
                      for k,m in ts.items() if k in ("5","30")} for n,ts in v["metrics"].items()}}
                      for h,v in result["by_horizon"].items()}},sort_keys=True))

if __name__=="__main__":
    main()
