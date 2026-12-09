"""Chronological, research-only reliability evaluation of frozen shadow scores.

Use only the first timely writer batch, one frozen model at a time. A fixed
12-hour calibration window is followed by a 48-hour embargo; the probability
mapping is fitted only to complete labels from the calibration window. Later
complete labels evaluate the unchanged mapping. No live probability, scoring
change, model promotion, or statistical lift claim.
"""
from bisect import bisect_right
from datetime import timedelta
from math import isfinite, log
from .shadow_learning_evidence import utc_time

CALIBRATION_HOURS = 12
HORIZON_HOURS = 48
MIN_CALIBRATION = 200
MIN_TEST = 100
MIN_POSITIVES = 10
MIN_NEGATIVES = 10
MIN_BIN = 20
MIN_COVERAGE = .8
BINS = 5
SAFETY = dict(production_applied=False, promotion_authorized=False,
              calibrated_probability=False, measured_lift_verified=False)


def first_timely_predictions(predictions):
    """Select the first recorded timely batch per writer before inspecting outcomes."""
    groups = {}
    seen = set()
    for p in predictions:
        if p.get("recording_scope") != "TIMELY_RECORDED_QUOTE_REFERENCE":
            continue
        key = p["prediction_id"]
        if key in seen:
            raise ValueError("Duplicate prospective prediction")
        seen.add(key)
        groups.setdefault((p["model_version"], p["batch_id"]), []).append(p)
    first = {}
    for key, rows in groups.items():
        writers = {p["run_id"] for p in rows}
        if len(writers) != 1:
            raise ValueError("Calibration batch mixes writers")
        writer = next(iter(writers))
        order = (min(utc_time(p["recorded_at_utc"]) for p in rows), key)
        if writer not in first or order < first[writer]:
            first[writer] = order
    return [p for _, key in first.values() for p in groups[key]]


def _row(p, asof):
    entry, recorded = utc_time(p["entry_utc"]), utc_time(p["recorded_at_utc"])
    quote, feature = utc_time(p["quote_observed_at"]), utc_time(p["feature_asof_utc"])
    available = utc_time(p["model_available_utc"])
    score = p["shadow_score"]
    if (not available <= quote <= entry == recorded <= asof
            or recorded-quote > timedelta(minutes=10) or feature > quote
            or type(score) not in (int, float) or not isfinite(score)
            or p.get("liquidity_qualified") is not False):
        raise ValueError("Invalid timely calibration score provenance")
    return entry, float(score)


def _label(p, o, entry, asof):
    end = entry+timedelta(hours=HORIZON_HOURS)
    if o is None or o.get("coverage_complete") is not True:
        return None
    if (type(o.get("hit")) is not bool or o.get("outcome_status") != "MATURE"
            or o.get("pair") != p["pair"] or utc_time(o["entry_utc"]) != entry
            or utc_time(o["label_mature_utc"]) != end or end > asof):
        raise ValueError("Invalid complete 48h calibration label")
    return int(o["hit"])


def _stats(rows, labels, asof):
    complete = []
    mature = 0
    for p, entry, score in rows:
        mature += int(entry+timedelta(hours=HORIZON_HOURS) <= asof)
        y = _label(p, labels.get(p["prediction_id"]), entry, asof)
        if y is not None:
            complete.append((score, y))
    positives = sum(y for _, y in complete)
    stats = dict(anchors=len(rows), mature=mature, complete=len(complete),
                 positive=positives, negative=len(complete)-positives,
                 immature=len(rows)-mature, unknown_mature=mature-len(complete),
                 coverage=len(complete)/mature if mature else None)
    return complete, stats


def _enough(s, minimum):
    return (s["complete"] >= minimum and s["positive"] >= MIN_POSITIVES
            and s["negative"] >= MIN_NEGATIVES and s["coverage"] >= MIN_COVERAGE)


def evaluate_model(predictions, labels, version, asof):
    out = dict(schema="purged_shadow_calibration_v1", model_version=version,
               scope="FIRST_TIMELY_SCORED_SHARD_PER_WRITER_RESEARCH_ONLY",
               horizon_hours=HORIZON_HOURS, target="OBSERVED_CANDLE_HIGH_PLUS_30PCT",
               calibration_window_hours=CALIBRATION_HOURS, purge_hours=HORIZON_HOURS,
               **SAFETY)
    rows = [(p, *_row(p, asof)) for p in predictions if p["model_version"] == version]
    if not rows:
        return dict(out, status="NO_TIMELY_PREDICTIONS")
    start = min(entry for _, entry, _ in rows)
    cutoff = start+timedelta(hours=CALIBRATION_HOURS)
    test_start = cutoff+timedelta(hours=HORIZON_HOURS)
    cal, cal_stats = _stats([r for r in rows if start <= r[1] < cutoff], labels, asof)
    test, test_stats = _stats([r for r in rows if r[1] >= test_start], labels, asof)
    out.update(calibration_start=start.isoformat(), calibration_end=cutoff.isoformat(),
               test_start=test_start.isoformat(), evaluation_asof=asof.isoformat(),
               calibration=cal_stats, test=test_stats,
               embargo_anchors=sum(cutoff <= r[1] < test_start for r in rows))
    # Never fit a partially matured calibration window or use test labels
    # to choose the bins, smoothing, comparison model, or threshold.
    if asof < test_start:
        return dict(out, status="CALIBRATION_WINDOW_NOT_MATURE")
    if not _enough(cal_stats, MIN_CALIBRATION):
        return dict(out, status="INSUFFICIENT_CALIBRATION_EVIDENCE")
    if not _enough(test_stats, MIN_TEST):
        return dict(out, status="INSUFFICIENT_TEST_EVIDENCE")
    scores = sorted(s for s, _ in cal)
    cuts = sorted({scores[len(scores)*i//BINS] for i in range(1, BINS)
                   if scores[len(scores)*i//BINS] > scores[0]})
    counts = [0]*(len(cuts)+1)
    hits = [0]*len(counts)
    for score, y in cal:
        k = bisect_right(cuts, score)
        counts[k] += 1
        hits[k] += y
    if len(counts) < 2 or min(counts) < MIN_BIN:
        return dict(out, status="INSUFFICIENT_SCORE_BIN_SUPPORT")
    probabilities = [(h+1)/(n+2) for h, n in zip(hits, counts)]
    prior = (cal_stats["positive"]+1)/(cal_stats["complete"]+2)
    test_counts, test_hits = [0]*len(counts), [0]*len(counts)
    brier = base_brier = loss = base_loss = 0.
    for score, y in test:
        k = bisect_right(cuts, score)
        p = probabilities[k]
        test_counts[k] += 1
        test_hits[k] += y
        brier += (p-y)**2
        base_brier += (prior-y)**2
        loss -= log(p if y else 1-p)
        base_loss -= log(prior if y else 1-prior)
    n = len(test)
    bins = [dict(index=i, calibration_complete=counts[i], calibration_hits=hits[i],
                 estimated_frequency=probabilities[i], test_complete=test_counts[i],
                 test_hits=test_hits[i],
                 test_frequency=test_hits[i]/test_counts[i] if test_counts[i] else None)
            for i in range(len(counts))]
    return dict(out, status="DESCRIPTIVE_HELDOUT_RELIABILITY_EVALUATED",
                calibration_base_rate=prior, score_bin_cutpoints=cuts, bins=bins,
                brier=brier/n, baseline_brier=base_brier/n,
                log_loss=loss/n, baseline_log_loss=base_loss/n,
                expected_calibration_error=sum(
                    abs(probabilities[i]-test_hits[i]/test_counts[i])*test_counts[i]
                    for i in range(len(counts)) if test_counts[i])/n)


def evaluate_prospective_calibration(predictions, outcomes, *, active_version,
                                     by_version, evaluation_asof_utc):
    """Evaluate active and outcome-blind largest mature historical comparator."""
    asof = utc_time(evaluation_asof_utc)
    first = first_timely_predictions(predictions)
    labels = {}
    for o in outcomes:
        if o.get("horizon_hours") != HORIZON_HOURS:
            continue
        key = o["prediction_id"]
        if key in labels:
            raise ValueError("Duplicate 48h calibration outcome")
        labels[key] = o
    refs = [(v, m["48"]["selected_per_scanner"]) for v,m in by_version.items()
            if v != active_version and m["48"]["selected_per_scanner"] > 0]
    refs.sort(key=lambda x:(-x[1], x[0]))
    return dict(schema="prospective_calibration_report_v1", **SAFETY,
                reference_rule="MOST_COMPLETE_48H_SELECTIONS_EXCLUDING_ACTIVE",
                active=evaluate_model(first, labels, active_version, asof) if active_version else None,
                reference=evaluate_model(first, labels, refs[0][0], asof) if refs else None)
