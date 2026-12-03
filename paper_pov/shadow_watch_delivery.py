"""Compact research WATCH references, never trading or calibrated odds.

The producer is called with the existing independently verified ledger artifact
and the as-of model used for scoring, not the newly fitted candidate.
"""
from datetime import timedelta
from math import isfinite
from .shadow_learning_evidence import canonical_digest, utc_time

SCOPE = "CURRENT_ROTATING_SHARD_NOT_FULL_UNIVERSE"
SCHEMA = "paper_shadow_watch_reference_v1"


def _number(x):
    return type(x) in (int, float) and isfinite(x)


def _ticker_screen(spread, notional):
    """Descriptive source-ticker screen, not executable liquidity proof."""
    if (not _number(spread) or spread < 0
            or not _number(notional) or notional < 0):
        raise ValueError("Invalid source ticker liquidity evidence")
    reasons = []
    if spread > 45:
        reasons.append("SPREAD_ABOVE_45_BPS")
    if notional < 100000:
        reasons.append("NOTIONAL_BELOW_100000_USD")
    return reasons


def compact_shadow_watch(observed, writer, ledger, scoring_model, available, *, source_report=None):
    """Bind the original retained top-five predictions to exact writer quotes.

    No replacement picks if a top-five row is untimely. A missing model or
    untimely row abstains; price and score remain research references.
    """
    out = dict(schema=SCHEMA, scope=SCOPE, status="UNAVAILABLE",
               candidates=[], production_applied=False, buy_approved=False,
               calibrated_probability=False, liquidity_qualified=False)
    snapshot = observed.get("prospective_shadow", {}).get("prospective_snapshot")
    if not snapshot or not scoring_model or not available:
        return dict(out, reason="NO_PROSPECTIVE_MODEL_SNAPSHOT")
    if scoring_model.get("schema") not in ("market_wide_archive_shadow_v1",
                                           "market_wide_cumulative_shadow_v1"):
        return dict(out, reason="NO_ELIGIBLE_FITTED_MODEL")
    model = scoring_model["model"]
    if (scoring_model.get("digest") != canonical_digest(
            {k:v for k,v in scoring_model.items() if k!="digest"})
            or scoring_model.get("production_applied") is not False
            or scoring_model.get("promotion_authorized") is not False
            or model.get("status") != "SHADOW_ONLY"
            or model.get("version") != canonical_digest(
                {k:v for k,v in model.items() if k!="version"})):
        raise ValueError("Invalid fitted shadow scoring model")
    latest = ledger["runs"][-1]
    asof = utc_time(latest["as_of"])
    ready, train = utc_time(available), utc_time(model["training_end_utc"])
    if (ledger["generation"] != writer["ledger_generation"]
            or ledger["sha256"] != writer["ledger_sha256"]
            or latest["source_sha"] != writer["source_sha"]
            or asof != utc_time(writer["as_of"])
            or observed["ledger_run_id"] != latest["id"]
            or observed["ledger_generation"] != ledger["generation"]
            or utc_time(observed["evaluation_asof_utc"]) != asof):
        raise ValueError("Shadow watch source writer mismatch")
    if not train <= ready < asof or asof < train + timedelta(hours=48):
        raise ValueError("Shadow model not available before purged scan")
    # The canonical writer's exact report preserves spread/notional even for
    # rejected markets; the compact ledger alone retains only the price.
    if source_report is None:
        return dict(out, reason="NO_SOURCE_TICKER_REPORT")
    report_sha = canonical_digest(source_report)
    if (report_sha != latest.get("report_sha256")
            or source_report.get("mode") != "PAPER_ONLY"
            or source_report.get("production_applied") is not False
            or source_report.get("buy_approved") is not False
            or utc_time(source_report["as_of"]) != asof):
        raise ValueError("Source ticker report does not match exact ledger run")
    observations = source_report["observations"]
    ticker_by_pair = {q["pair"]:q for q in observations}
    if (len(ticker_by_pair) != len(observations)
            or len(observations) != source_report.get("observed_markets")
            or len(observations) != latest.get("observation_count")):
        raise ValueError("Source ticker report inventory mismatch")
    if (snapshot.get("scope") != SCOPE
            or snapshot.get("production_applied") is not False
            or snapshot.get("promotion_authorized") is not False
            or snapshot["model_version"] != model["version"]):
        raise ValueError("Shadow snapshot model or scope mismatch")
    rows = snapshot["predictions"]
    if len(rows)>30 or len({p["pair"] for p in rows})!=len(rows):
        raise ValueError("Invalid shadow shard size")
    if any(not _number(p["shadow_score"]) for p in rows):
        raise ValueError("Invalid shadow score")
    if rows != sorted(rows,key=lambda p:(-p["shadow_score"],p["pair"])):
        raise ValueError("Invalid shadow shard ordering")
    quotes={q["pair"]:q for q in ledger["observations"] if q["run_id"]==latest["id"]}
    state=observed["continuity_state"]
    # Only use the immutable first recording; repeated later evaluations
    # must not refresh its quote, timestamp or original score.
    retained={p["prediction_id"]:p for p in state.get("shadow_predictions",[])
              if p["run_id"]==latest["id"] and p["batch_id"]==snapshot["batch_id"]}
    for rank,p in enumerate(rows,1):
        if p["shadow_rank"]!=rank or p["shadow_top_k"]!=(rank<=5):
            raise ValueError("Invalid shadow top-five rank")
        if rank>5:
            continue
        old=retained.get(p["prediction_id"])
        if old is None or any(old.get(k)!=p[k] for k in
                ("pair","run_id","batch_id","model_version","model_available_utc",
                 "feature_asof_utc","entry_price","shadow_score","shadow_rank","shadow_top_k")):
            raise ValueError("Unretained or changed shadow prediction")
        if (old["run_id"]!=latest["id"] or old["batch_id"]!=snapshot["batch_id"]
                or old["model_version"]!=model["version"]
                or utc_time(old["model_available_utc"])!=ready
                or old["liquidity_qualified"] is not False
                or old["prediction_id"]!=canonical_digest([snapshot["batch_id"],old["pair"]])):
            raise ValueError("Invalid shadow prediction identity")
        q=quotes[old["pair"]]
        quote=utc_time(old["quote_observed_at"])
        recorded=utc_time(old["recorded_at_utc"])
        if (not _number(old["entry_price"]) or old["entry_price"]<=0
                or old["entry_price"]!=q["price"] or quote!=utc_time(q["at"])
                or not ready<=quote<=asof<=recorded
                or asof-quote>timedelta(minutes=3)
                or utc_time(old["feature_asof_utc"])>quote):
            raise ValueError("Invalid same-writer shadow quote reference")
        if (old["recording_scope"]!="TIMELY_RECORDED_QUOTE_REFERENCE"
                or recorded-quote>timedelta(minutes=10)
                or utc_time(old["entry_utc"])!=recorded):
            continue
        ticker = ticker_by_pair[old["pair"]]
        if (ticker["price"] != old["entry_price"]
                or utc_time(ticker["observed_at"]) != quote
                or ticker.get("source") != "kraken_public_ticker_client_observed"):
            raise ValueError("Source ticker quote does not match prediction")
        spread, notional = ticker["spread_bps"], ticker["notional_24h_usd"]
        reasons = _ticker_screen(spread, notional)
        out["candidates"].append(dict(pair=old["pair"], rank=rank,
            prediction_id=old["prediction_id"], score=old["shadow_score"],
            price_reference_usd=old["entry_price"], quote_observed_at=old["quote_observed_at"],
            recorded_at_utc=old["recorded_at_utc"], feature_asof_utc=old["feature_asof_utc"],
            baseline_watch=old["baseline_watch"], liquidity_qualified=False,
            source_ticker_spread_bps=spread, source_ticker_notional_24h_usd=notional,
            source_ticker_screen_reasons=reasons, source_ticker_screen_pass=not reasons))
    out.update(status="PAPER_WATCH_REFERENCES" if out["candidates"] else "NO_TIMELY_CANDIDATES",
               model_version=model["version"], model_available_utc=available,
               model_training_end_utc=model["training_end_utc"], ledger_run_id=latest["id"],
               writer_run_id=str(writer["run_id"]), source_sha=writer["source_sha"],
               ledger_generation=writer["ledger_generation"], ledger_sha256=writer["ledger_sha256"],
               batch_id=snapshot["batch_id"], scored_markets=len(rows),
               source_report_sha256=report_sha,
               source_ticker_screen_scope="SAMPLED_TICKER_45BPS_100K_NOT_EXECUTABLE_LIQUIDITY")
    return out


def verify_shadow_watch_delivery(receipt, learning_run, owner_job, artifact,
                                 source_publication, source_writer,
                                 delivered_publication, *, delivered_at):
    """Only current independently verified receipts with still-fresh quotes.

    A lagging or missing learning receipt never withholds valid price results.
    """
    from .learning_delivery import verify_learning_delivery
    verified=verify_learning_delivery(receipt,learning_run,owner_job,artifact,
                                      source_publication,source_writer,delivered_publication)
    watch=receipt.get("shadow_watch")
    if verified["status"]!="CURRENT":
        return {"status":"LAGGING","candidates":[]}
    if not watch or watch.get("status")!="PAPER_WATCH_REFERENCES":
        return {"status":"NO_CURRENT_SHADOW_WATCH","candidates":[]}
    if (watch.get("schema")!=SCHEMA or watch.get("scope")!=SCOPE
            or watch.get("production_applied") is not False or watch.get("buy_approved") is not False
            or watch.get("calibrated_probability") is not False or watch.get("liquidity_qualified") is not False
            or watch.get("model_version")!=receipt.get("active_model_version")):
        raise ValueError("Invalid shadow watch receipt")
    report_sha = watch.get("source_report_sha256")
    if (not isinstance(report_sha,str) or len(report_sha)!=64
            or any(c not in "0123456789abcdef" for c in report_sha)
            or watch.get("source_ticker_screen_scope")!="SAMPLED_TICKER_45BPS_100K_NOT_EXECUTABLE_LIQUIDITY"):
        raise ValueError("Missing source ticker report evidence")
    for k in ("writer_run_id","source_sha","ledger_generation","ledger_sha256"):
        if watch.get(k)!=receipt.get(k):
            raise ValueError("Shadow watch receipt source mismatch")
    now=utc_time(delivered_at)
    asof=utc_time(receipt["evaluation_asof_utc"])
    ready=utc_time(watch["model_available_utc"])
    train=utc_time(watch["model_training_end_utc"])
    if not train<=ready<asof or asof<train+timedelta(hours=48):
        raise ValueError("Invalid shadow watch model timing")
    if not timedelta(0)<=now-asof<=timedelta(minutes=10):
        return {"status":"STALE_SHADOW_WATCH","candidates":[]}
    fresh=[]
    rows=watch["candidates"]
    if not isinstance(rows,list) or len(rows)>5 or len({p["pair"] for p in rows})!=len(rows):
        raise ValueError("Invalid shadow watch selection")
    previous_rank=0
    for p in rows:
        q,recorded=utc_time(p["quote_observed_at"]),utc_time(p["recorded_at_utc"])
        if (type(p["rank"]) is not int or not previous_rank<p["rank"]<=5
                or p["liquidity_qualified"] is not False
                or not _number(p["score"]) or not _number(p["price_reference_usd"])
                or p["price_reference_usd"]<=0 or not ready<=q<=asof<=recorded
                or recorded-q>timedelta(minutes=10)
                or utc_time(p["feature_asof_utc"])>q):
            raise ValueError("Invalid shadow watch row")
        reasons = _ticker_screen(p["source_ticker_spread_bps"], p["source_ticker_notional_24h_usd"])
        if (p["source_ticker_screen_reasons"]!=reasons
                or p["source_ticker_screen_pass"] is not (not reasons)):
            raise ValueError("Invalid source ticker screen result")
        previous_rank=p["rank"]
        if recorded<=now and timedelta(0)<=now-q<=timedelta(minutes=10):
            fresh.append(p)
    return dict(watch,status="PAPER_WATCH_REFERENCES" if fresh else "STALE_SHADOW_WATCH",
                candidates=fresh)
