"""Market-wide observed surge census on the immutable older-scanner archive.

No live inputs, trading, production scoring changes, or calibrated odds.
Episodes are deterministic first-crossing clusters, not exchange-complete events.
"""
import argparse
from bisect import bisect_right
from collections import defaultdict
from datetime import timedelta
import hashlib
import json
from pathlib import Path
from paper_pov.actual_legacy_alert_replay import K, GAP, SOURCE, load_history, prepare, select

HORIZON = timedelta(hours=48)
MIN_LEAD = timedelta(hours=1)
TARGET = 1.30

def crossing_status(at, price, timeline):
    """Separate a gap-bounded observed crossing, complete miss and unknown."""
    times, rows = timeline
    i = bisect_right(times, at)
    prior = at
    target = at + HORIZON
    for t, bid, _ in rows[i:bisect_right(times, target)]:
        if t-prior > GAP:
            return "unknown_gap", None
        if bid >= TARGET*price:
            return "observed_crossing", t
        prior = t
    if target-prior > GAP:
        return "unknown_gap", None
    return "complete_no_crossing", None


def first_crossing(at, price, timeline):
    """Only observed future bids in a gap-bounded path count."""
    return crossing_status(at, price, timeline)[1]

def prior_move(at, price, timeline):
    times, rows = timeline
    i = bisect_right(times, at-timedelta(minutes=30))-1
    if i < 0 or times[i] < at-timedelta(minutes=90):
        return None
    return 100*(price/rows[i][2]-1)

def cluster(anchors):
    """Group same-pair crossings within 48h of the first crossing, not alert time."""
    groups=[]
    for a in sorted(anchors,key=lambda x:(x["cross"],x["at"])):
        if not groups or a["cross"]-groups[-1][0]["cross"]>=HORIZON:
            groups.append([])
        groups[-1].append(a)
    return groups

def census(scans,timelines):
    if not scans:
        raise ValueError("empty archive")
    latest=scans[-1][1]
    names=("actual_old_watch","old_raw_gate","no_utc_gate_raw_score","quiet_sampled_research")
    anchors=defaultdict(list)
    all_anchors=defaultdict(list)
    all_status={"observed_crossing":0,"complete_no_crossing":0,"unknown_gap":0}
    comparable_status=dict(all_status)
    batch_count=checked=mature_batches=0
    for _,at,quotes,watch,_ in scans:
        if at+HORIZON>latest:
            continue
        picks=select(at,quotes,watch,timelines)
        mature_batches+=1
        comparable=all(len(picks[n])==K for n in names)
        batch_count+=int(comparable)
        sets={n:set(v) for n,v in picks.items()}
        spread_qualified=sorted((q for q in quotes.values() if q["spread_bps"]<=40),
                                key=lambda q:(-q["score"],q["pair"]))
        for rank,q in enumerate(spread_qualified,1):
            pair=q["pair"]
            status,cross=crossing_status(at,q["price"],timelines[pair])
            all_status[status]+=1
            if comparable:
                checked+=1
                comparable_status[status]+=1
            if cross is None:
                continue
            move=prior_move(at,q["price"],timelines[pair])
            early=move is not None and abs(move)<=3 and cross-at>=MIN_LEAD
            all_anchors[pair].append({"at":at,"cross":cross,"comparable":comparable,"early":early})
            if not comparable:
                continue
            opening=q["move24_pct"]
            rejected=[]
            if q["score"]<35:
                rejected.append("score_below_35")
            if not .5<=opening<=12:
                rejected.append("utc_open_outside_old_gate")
            if not rejected and pair not in sets["old_raw_gate"]:
                rejected.append("outside_top5_raw_gate")
            anchors[pair].append({"at":at,"cross":cross,"move":move,
                "open_move":opening,"spread":q["spread_bps"],"raw_rank":rank,
                "old_raw_rejection":rejected,
                "selected":[n for n in names if pair in sets[n]],
                "early":move is not None and abs(move)<=3 and cross-at>=MIN_LEAD})
    all_clusters=[g for rows in all_anchors.values() for g in cluster(rows)]
    coverage={"mature_batches":mature_batches,
              "excluded_non_equal_budget_batches":mature_batches-batch_count,
              "all_mature_spread_qualified_anchors":sum(all_status.values()),
              "all_mature_anchor_outcome_status":all_status,
              "equal_budget_anchor_outcome_status":comparable_status,
              "all_observed_distinct_crossing_clusters":len(all_clusters),
              "all_observed_clusters_with_early_anchor":sum(any(a["early"] for a in g) for g in all_clusters),
              "all_observed_clusters_without_equal_budget_anchor":sum(not any(a["comparable"] for a in g) for g in all_clusters),
              "all_observed_clusters_without_equal_budget_early_anchor":sum(
                  any(a["early"] for a in g) and not any(a["early"] and a["comparable"] for a in g) for g in all_clusters)}
    events=[]
    totals={n:{"events_detected":0,"early_events_detected":0,"lead_hours":[]} for n in names}
    for pair,rows in sorted(anchors.items()):
        for group in cluster(rows):
            start=group[0]["cross"]
            # Count any anchor in cluster, but record time to its own +30% crossing.
            first=min(group,key=lambda a:a["at"])
            detections={}
            for n in names:
                hits=[a for a in group if n in a["selected"]]
                early=[a for a in hits if a["early"]]
                totals[n]["events_detected"]+=bool(hits)
                totals[n]["early_events_detected"]+=bool(early)
                if hits:
                    best=min(hits,key=lambda a:a["at"])
                    lead=(best["cross"]-best["at"]).total_seconds()/3600
                    totals[n]["lead_hours"].append(lead)
                    detections[n]={"alert_at":best["at"].isoformat(),"cross_at":best["cross"].isoformat(),
                                   "lead_hours":lead,"early":bool(early)}
            events.append({"pair":pair,"cluster_first_cross":start.isoformat(),
                "earliest_qualified_anchor":first["at"].isoformat(),
                "positive_anchors":len(group),
                "early_positive_anchors":sum(a["early"] for a in group),
                "earliest_anchor_old_raw_rejection":first["old_raw_rejection"],
                "earliest_anchor_utc_open_move_pct":first["open_move"],
                "earliest_anchor_raw_rank":first["raw_rank"],"detections":detections})
    for n,t in totals.items():
        leads=t.pop("lead_hours")
        t["events_missed"]=len(events)-t["events_detected"]
        t["event_recall_observed_only"]=t["events_detected"]/len(events) if events else None
        t["mean_first_alert_lead_hours"]=sum(leads)/len(leads) if leads else None
    return {"schema":"legacy_observed_market_event_census_v1","source_history_commit":SOURCE,
            "equal_budget_batches":batch_count,"spread_qualified_anchors_examined":checked,
            "observed_positive_anchors":sum(len(v) for v in anchors.values()),
            "distinct_crossing_clusters":len(events),"strategy_metrics":totals,"events":events,
            "market_coverage_audit":coverage,
            "definition":"Observed future bid >=1.30 times entry last within 48h, no gap >45m before crossing; spread <=40bps at entry; same-pair crossings grouped within 48h of first; early = >=1h lead and abs 30–90m sampled prior move <=3%",
            "limitations":["Spread qualification is not proof of liquidity; retained raw score is composite",
                           "Unknown gaps and unobserved highs mean this is a lower-bound observed census, not complete exchange recall",
                           "Descriptive same-archive analysis, not untouched holdout or exact modern scanner replay"],
            "production_applied":False,"buy_approved":False,"measured_lift_verified":False}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("history",type=Path)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    scans,timelines=prepare(load_history(a.history))
    result=census(scans,timelines)
    with a.history.open("rb") as f:
        result["source_database_sha256"]=hashlib.file_digest(f,"sha256").hexdigest()
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="events"},sort_keys=True))
    for e in result["events"]:
        print("EVENT",json.dumps(e,sort_keys=True))

if __name__=="__main__":
    main()
