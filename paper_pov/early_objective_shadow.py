"""Learned early-gainer objectives using only historical as-of features.

Research only. A 30% candle-high excursion is not an executable return.
Missing coverage is not a negative; early-positive timing is conservative.
"""
import math
from datetime import timedelta

from .frozen_historical_shadow import NAMES
from .heldout_outcome_adapter import train_shadow_challenger
from .shadow_learning_evidence import canonical_digest, utc_time

EXTRA = ("log_volume_accel", "log_trade_accel", "activity_x_quiet",
         "activity_x_positive_momentum", "momentum_acceleration", "reversal_activity",
         "extended_rally")
FEATURES = NAMES + EXTRA


def interaction_features(f):
    if not all(type(f.get(n)) in (int, float) and math.isfinite(f[n]) for n in NAMES):
        return None
    m5, m15, m60, volume, trades, sigma = (f[n] for n in NAMES)
    if min(volume, trades, sigma) < 0:
        return None
    v, t = math.log1p(min(volume,100)), math.log1p(min(trades,100))
    activity = v+t
    # Predeclared transformations, not fit using holdout observations.
    bounded = lambda x: max(-1., min(1., x))
    quiet = 1 / (1 + 40*abs(m60) + 80*sigma)
    extras = (v, t, activity*quiet, activity*max(0.,bounded(m15)),
              bounded(m5)-bounded(m60)/12, activity*max(0.,-bounded(m60))*max(0.,bounded(m5)),
              max(0.,bounded(m60)-.03))
    return {**{n:f[n] for n in NAMES}, **dict(zip(EXTRA, extras))}


CONTEXT = ("return_6h", "return_24h", "has_6h_reference", "has_24h_reference",
           "relative_momentum_60m", "relative_activity", "has_cross_section",
           "quiet_6h_activity", "momentum_vs_6h_trend")


def historical_context(predictions):
    """Point-in-time hourly price references and same-time market context.

    Exact earlier observed anchors only; no interpolation or assumption of
    continuous hourly prices. Unknown context is encoded by explicit flags
    and neutral numeric inputs. Relative strength is against the observed
    archive cross section, not a verified live eligible universe.
    """
    from statistics import median
    by_pair_time={}
    sections={}
    prepared=[]
    for p in predictions:
        f=interaction_features(p.get("features",{}))
        if f is None:
            continue
        at=utc_time(p["entry_utc"])
        if utc_time(p["feature_asof_utc"])>at:
            raise ValueError("Context feature lookahead")
        pair=p.get("pair")
        price=p.get("entry_price")
        valid_price=type(price) in (int,float) and math.isfinite(price) and price>0
        if isinstance(pair,str) and pair and valid_price:
            identity=(pair,at)
            if identity in by_pair_time:
                raise ValueError("Duplicate contextual market anchor")
            by_pair_time[identity]=price
        sections.setdefault(at,[]).append((f["momentum_60m"],f["log_volume_accel"]+f["log_trade_accel"]))
        prepared.append((p,at,pair,price if valid_price else None,f))
    medians={at:(median(x[0] for x in rows),median(x[1] for x in rows))
             for at,rows in sections.items() if len(rows)>=10}
    result={}
    for p,at,pair,price,f in prepared:
        reference6=by_pair_time.get((pair,at-timedelta(hours=6)))
        reference24=by_pair_time.get((pair,at-timedelta(hours=24)))
        has6=price is not None and reference6 is not None
        has24=price is not None and reference24 is not None
        # Clip only the model input, not outcome returns or reference prices.
        ret6=max(-2.,min(2.,price/reference6-1)) if has6 else 0.
        ret24=max(-2.,min(2.,price/reference24-1)) if has24 else 0.
        activity=f["log_volume_accel"]+f["log_trade_accel"]
        relative=medians.get(at)
        values=(ret6,ret24,float(has6),float(has24),
                f["momentum_60m"]-relative[0] if relative is not None else 0.,
                activity-relative[1] if relative is not None else 0.,
                float(relative is not None),
                activity/(1+20*abs(ret6)) if has6 else 0.,
                f["momentum_60m"]-ret6/6 if has6 else 0.)
        result[p["prediction_id"]]={**f,**dict(zip(CONTEXT,values))}
    return result


def early_label(p, o):
    """Complete target: +30%, >=1h conservative lead, <=3% prior 60m move."""
    if o.get("coverage_complete") is not True or type(o.get("hit")) is not bool:
        return None
    if not o["hit"]:
        return False
    momentum=p.get("features",{}).get("momentum_60m")
    if type(momentum) not in (int,float) or not math.isfinite(momentum):
        return None
    if abs(momentum) > .03:
        return False
    lead=o.get("observed_lead_hours_upper_bound")
    if type(lead) not in (int,float) or not math.isfinite(lead) or not 0<lead<=48:
        return None
    return lead >= 1+5/60



def common_event_metrics(batches, labels, names, *, include_partial=False):
    """Compare unique complete-positive event proxies on identical ranked batches.

    The denominator is the scored archive subset, not exchange-wide coverage.
    Use the same six-hour crossing-cluster rule as prospective evaluation.
    Count an alert only before the first cluster crossing's candle open.
    In sensitivity mode a partial window may hide an earlier crossing, so
    timings are only proxies to observed candles, never confirmed early lead.
    """
    from collections import defaultdict
    selected = {n:set() for n in names}
    by_pair = defaultdict(list)
    seen = set()
    missing_timing = common = excluded = 0
    partial_ids = set()
    for rows, ranks in batches:
        if any(n not in ranks for n in names):
            excluded += 1
            continue
        ids = {p["prediction_id"] for p in rows}
        budget = len(ranks[names[0]])
        if not budget or any(len(ranks[n]) != budget or len(set(ranks[n])) != budget
                             or not set(ranks[n]) <= ids for n in names):
            raise ValueError("Non-comparable event alert budget")
        if len(ids) != len(rows) or ids & seen:
            raise ValueError("Duplicate event candidate")
        seen.update(ids)
        common += 1
        for n in names:
            selected[n].update(ranks[n])
        for p in rows:
            k = p["prediction_id"]
            o = labels.get(k, {})
            complete = o.get("coverage_complete") is True and o.get("hit") is True
            partial = (include_partial and o.get("coverage_complete") is False
                       and o.get("crossing_evidence") == "PARTIAL_WINDOW")
            if not (complete or partial):
                continue
            try:
                pair = p["pair"]
                entry = utc_time(p["entry_utc"])
                cross = utc_time(o["observed_crossing_candle_close_utc"])
                if not isinstance(pair,str) or not pair or not entry < cross <= entry+timedelta(hours=48):
                    raise ValueError("Invalid event timing")
            except (KeyError, TypeError, ValueError):
                missing_timing += 1
                continue
            if partial:
                partial_ids.add(k)
            by_pair[pair].append((cross, entry, k, p.get("features",{}).get("momentum_60m")))
    clusters = []
    for pair, records in sorted(by_pair.items()):
        previous = None
        for row in sorted(records, key=lambda r:(r[0],r[1],r[2])):
            if previous is None or row[0]-previous > timedelta(hours=6):
                clusters.append((pair, []))
            clusters[-1][1].append(row)
            previous = row[0]
    metrics = {n:dict(selected_alerts=len(selected[n]), known_false_alerts=0, unknown_alerts=0,
                      detected_events=0, early_events=0, lead_hours=[]) for n in names}
    for n in names:
        for k in selected[n]:
            o = labels.get(k,{})
            if o.get("coverage_complete") is not True or type(o.get("hit")) is not bool:
                metrics[n]["unknown_alerts"] += 1
            elif not o["hit"]:
                metrics[n]["known_false_alerts"] += 1
    opportunities = 0
    event_rows = []
    for pair, group in clusters:
        first = group[0][0]
        bound = first-timedelta(minutes=5)
        valid = [r for r in group if r[1]<bound]
        early = {r[2] for r in valid if bound-r[1]>=timedelta(hours=1)
                 and type(r[3]) in (int,float) and math.isfinite(r[3]) and abs(r[3])<=.03}
        opportunities += bool(early)
        detections = {}
        for n in names:
            hits = [r for r in valid if r[2] in selected[n]]
            if not hits:
                continue
            lead = (bound-min(r[1] for r in hits)).total_seconds()/3600
            is_early = bool(early & selected[n])
            m = metrics[n]
            m["detected_events"] += 1
            m["early_events"] += int(is_early)
            m["lead_hours"].append(lead)
            detections[n] = {"lead_hours_lower_bound":lead,"early":is_early}
        event_rows.append({"pair":pair,"first_crossing_close_utc":first.isoformat(),
                           "positive_anchors":len(group),"early_opportunity":bool(early),
                           "detections":detections})
    for m in metrics.values():
        leads = m.pop("lead_hours")
        m["missed_events"] = len(clusters)-m["detected_events"]
        m["missed_early_opportunities"] = opportunities-m["early_events"]
        m["event_recall_observed_only"] = m["detected_events"]/len(clusters) if clusters else None
        m["early_opportunity_recall"] = m["early_events"]/opportunities if opportunities else None
        m["mean_lead_hours_lower_bound"] = sum(leads)/len(leads) if leads else None
    report = dict(scope="COMMON_HELDOUT_ARCHIVE_BATCHES_NOT_FULL_MARKET",
                baseline="ABS_60M_MOMENTUM_PROXY_NOT_ACTUAL_PRODUCTION",
                event_definition="COMPLETE_POSITIVE_PAIR_CONSECUTIVE_CROSSINGS_WITHIN_6H",
                common_batches=common, excluded_batches_missing_model=excluded,
                common_candidate_anchors=len(seen), known_events=len(clusters),
                early_opportunities=opportunities, positive_anchors_missing_event_timing=missing_timing,
                metrics=metrics, events=event_rows, measured_lift_verified=False,
                production_applied=False, promotion_authorized=False)
    if include_partial:
        # Keep unknown alert counts unchanged; observed positive anchors in
        # incomplete windows remain a subset, not complete labels.
        report["scope"] = "PARTIAL_WINDOW_OBSERVED_CROSSING_SENSITIVITY_NOT_CONFIRMED_EARLY"
        report["event_definition"] = "COMPLETE_AND_PARTIAL_OBSERVED_PAIR_CROSSINGS_WITHIN_6H"
        report["partial_positive_anchors"] = len(partial_ids)
        report["partial_only_clusters"] = sum(all(r[2] in partial_ids for r in group) for _, group in clusters)
        report["mixed_clusters"] = sum(any(r[2] in partial_ids for r in group) and any(r[2] not in partial_ids for r in group) for _, group in clusters)
        report["complete_only_clusters"] = len(clusters)-report["partial_only_clusters"]-report["mixed_clusters"]
        report["observed_crossing_clusters"] = report.pop("known_events")
        report["quiet_lead_proxy_opportunities"] = report.pop("early_opportunities")
        report["timing_limitation"] = "Gaps may hide an earlier crossing; lead to observed candle open is not a lower bound on true first-crossing lead."
        for n, m in metrics.items():
            m["partial_observed_crossing_alerts_subset_of_unknown"] = len(selected[n] & partial_ids)
            for old,new in (("detected_events","observed_clusters_detected"),
                            ("missed_events","observed_clusters_missed"),
                            ("event_recall_observed_only","observed_cluster_recall"),
                            ("early_events","quiet_lead_proxy_events"),
                            ("missed_early_opportunities","missed_quiet_lead_proxy_opportunities"),
                            ("early_opportunity_recall","quiet_lead_proxy_recall"),
                            ("mean_lead_hours_lower_bound","mean_lead_to_observed_candle_open_hours")):
                m[new] = m.pop(old)
        for event, (_,group) in zip(event_rows,clusters):
            event["partial_positive_anchors"] = sum(r[2] in partial_ids for r in group)
            event["quiet_lead_proxy_opportunity"] = event.pop("early_opportunity")
            event["first_observed_crossing_close_utc"] = event.pop("first_crossing_close_utc")
            for d in event["detections"].values():
                d["lead_to_observed_candle_open_hours"] = d.pop("lead_hours_lower_bound")
                d["quiet_lead_proxy"] = d.pop("early")
    return report


def learned_replay(predictions, outcomes, batches, *, training_end_utc, holdout_start_utc):
    """Fit two frozen hypotheses, compare only on identical candidate batches.

    Original complete labels and complete early labels stay separate.
    All observed outcomes are retained in the evaluation; no holdout
    selection using the target, including missingness. Pairwise complete
    comparisons with the existing learned challenger complement broad bounds.
    """
    cutoff=utc_time(training_end_utc)
    start=utc_time(holdout_start_utc)
    if start < cutoff+timedelta(hours=48):
        raise ValueError("48h chronological purge required")
    by_id={}
    transformed=[]
    for p in predictions:
        key=p["prediction_id"]
        if key in by_id:
            raise ValueError("Duplicate learned candidate")
        if utc_time(p["feature_asof_utc"]) > utc_time(p["entry_utc"]):
            raise ValueError("Feature lookahead")
        by_id[key]=p
        f=interaction_features(p.get("features",{}))
        if f is not None:
            transformed.append(dict(p,features=f))
    labels={}
    early=[]
    original=[]
    for o in outcomes:
        key=o["prediction_id"]
        if o.get("horizon_hours")!=48 or key not in by_id:
            continue
        if key in labels:
            raise ValueError("Duplicate learned outcome")
        if utc_time(o["label_mature_utc"]) != utc_time(by_id[key]["entry_utc"])+timedelta(hours=48):
            raise ValueError("Invalid learned outcome maturity")
        labels[key]=o
        original.append(o)
        target=early_label(by_id[key],o)
        if target is not None:
            early.append(dict(o,hit=target))
    context=historical_context(predictions)
    contextual=[dict(p,features=context[p["prediction_id"]]) for p in predictions
                if p["prediction_id"] in context]
    fitted={}
    for name,target,inputs,feature_names in (
            ("learned_interactions",original,transformed,FEATURES),
            ("learned_early_objective",early,transformed,FEATURES),
            ("contextual_48h_objective",original,contextual,FEATURES+CONTEXT),
            ("contextual_early_objective",early,contextual,FEATURES+CONTEXT)):
        fit=train_shadow_challenger(inputs,target,training_end_utc=training_end_utc,
                                    holdout_start_utc=holdout_start_utc,feature_names=feature_names)
        scores=fit.pop("shadow_scores",{})
        fit["version"]=canonical_digest({k:v for k,v in fit.items() if k!="version"})
        fitted[name]=(fit,scores)
    names=("baseline","challenger",*fitted)
    def empty():
        return dict(selected=0,complete_hits=0,complete_misses=0,unknown=0,
                    partial_observed_hits=0,early_hits=0,early_unknown=0,
                    known_positive_anchors=0,known_missed_positive_anchors=0,
                    paired_batches_vs_challenger=0,paired_alerts_each=0,
                    paired_hits=0,paired_challenger_hits=0,
                    paired_early_alerts_each=0,paired_early_hits=0,paired_challenger_early_hits=0)
    metrics={n:empty() for n in names}
    from .specialist_shadow import SPECIALISTS, specialist_scores
    event_names=names+SPECIALISTS
    event_batches=[]
    for rows,base,control in batches:
        ids=[p["prediction_id"] for p in rows]
        budget=len(control)
        if (not budget or len(base)!=budget or len(ids)!=len(set(ids))
            or len(set(base))!=budget or len(set(control))!=budget
            or not set(base+control)<=set(ids)):
            raise ValueError("Invalid learned replay batch")
        if any(utc_time(by_id[k]["entry_utc"])<start for k in ids):
            raise ValueError("Pre-holdout candidate")
        ranks={"baseline":base,"challenger":control}
        for name,(fit,scores) in fitted.items():
            if fit["status"]=="SHADOW_ONLY" and all(k in scores for k in ids):
                ranks[name]=sorted(ids,key=lambda k:(-scores[k],k))[:budget]
        event_ranks=dict(ranks)
        specialist={k:specialist_scores(by_id[k].get("features",{})) for k in ids}
        if all(v is not None for v in specialist.values()):
            for n in SPECIALISTS:
                event_ranks[n]=sorted(ids,key=lambda k:(-specialist[k][n],k))[:budget]
        event_batches.append((rows,event_ranks))
        known={k:labels[k]["hit"] for k in ids if k in labels
               and labels[k].get("coverage_complete") is True and type(labels[k].get("hit")) is bool}
        early_known={k:v for k in known if (v:=early_label(by_id[k],labels[k])) is not None}
        positives=sum(known.values())
        for name,selection in ranks.items():
            m=metrics[name]
            m["known_positive_anchors"]+=positives
            m["known_missed_positive_anchors"]+=positives-sum(known.get(k,False) for k in selection)
            m["selected"]+=budget
            for k in selection:
                if k in known:
                    m["complete_hits" if known[k] else "complete_misses"]+=1
                else:
                    m["unknown"]+=1
                    o=labels.get(k,{})
                    if o.get("crossing_evidence")=="PARTIAL_WINDOW" and o.get("observed_crossing_candle_close_utc"):
                        crossing=utc_time(o["observed_crossing_candle_close_utc"])
                        entry=utc_time(by_id[k]["entry_utc"])
                        if entry<crossing<=entry+timedelta(hours=48):
                            m["partial_observed_hits"]+=1
                if k in early_known:
                    m["early_hits"]+=int(early_known[k])
                else:
                    m["early_unknown"]+=1
            if all(k in known for k in selection+control):
                m["paired_batches_vs_challenger"]+=1
                m["paired_alerts_each"]+=budget
                m["paired_hits"]+=sum(known[k] for k in selection)
                m["paired_challenger_hits"]+=sum(known[k] for k in control)
            if all(k in early_known for k in selection+control):
                m["paired_early_alerts_each"]+=budget
                m["paired_early_hits"]+=sum(early_known[k] for k in selection)
                m["paired_challenger_early_hits"]+=sum(early_known[k] for k in control)
    for m in metrics.values():
        n=m["selected"]
        m["observed_hit_lower_bound"]=m["complete_hits"]+m["partial_observed_hits"]
        m["precision_lower_bound"]=m["observed_hit_lower_bound"]/n if n else None
        m["precision_upper_bound"]=(m["complete_hits"]+m["unknown"])/n if n else None
        m["early_precision_lower_bound"]=m["early_hits"]/n if n else None
        m["early_precision_upper_bound"]=(m["early_hits"]+m["early_unknown"])/n if n else None
    context_coverage={}
    for name,group in (("before_training_cutoff",[p for p in contextual if utc_time(p["entry_utc"])<cutoff]),
                       ("heldout",[p for p in contextual if utc_time(p["entry_utc"])>=start])):
        context_coverage[name]={"anchors":len(group)}
        for flag in ("has_6h_reference","has_24h_reference","has_cross_section"):
            context_coverage[name][flag]=sum(int(p["features"][flag]) for p in group)
    result=dict(schema="learned_early_objectives_replay_v1",
                models={n:fit for n,(fit,_) in fitted.items()},metrics=metrics,
                contextual_feature_coverage=context_coverage,
                distinct_event_replay=common_event_metrics(event_batches,labels,event_names),
                observed_crossing_sensitivity=common_event_metrics(event_batches,labels,event_names,include_partial=True),
                scope="RETROSPECTIVE_ARCHIVE_FEATURE_COMPLETE_UNIVERSE",
                early_definition="COMPLETE_30PCT_48H_60M_ABS_LE_3PCT_LEAD_LOWER_BOUND_GE_1H",
                calibrated_probability=False,measured_lift_verified=False,
                production_applied=False,promotion_authorized=False)
    result["digest"]=canonical_digest(result)
    return result
