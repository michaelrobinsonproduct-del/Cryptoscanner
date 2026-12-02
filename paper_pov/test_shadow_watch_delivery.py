import unittest
from copy import deepcopy
from paper_pov.shadow_learning_evidence import canonical_digest
from paper_pov.shadow_watch_delivery import compact_shadow_watch, verify_shadow_watch_delivery, SCOPE


class ShadowWatchDeliveryTests(unittest.TestCase):
    def setUp(self):
        self.at="2026-12-01T12:00:00Z"
        self.ready="2026-11-30T12:00:00Z"
        m=dict(status="SHADOW_ONLY",training_end_utc="2026-11-28T00:00:00Z")
        m["version"]=canonical_digest(m)
        self.model=dict(schema="market_wide_cumulative_shadow_v1",model=m,
                        production_applied=False,promotion_authorized=False)
        self.model["digest"]=canonical_digest(self.model)
        self.writer=dict(run_id="9",source_sha="a"*40,ledger_generation=10,
                         ledger_sha256="b"*64,as_of=self.at)
        self.ledger=dict(generation=10,sha256="b"*64,
                         runs=[dict(id="ledger-run",as_of=self.at,source_sha="a"*40)],
                         observations=[dict(run_id="ledger-run",pair="AUSD",price=1.,at=self.at)])
        self.source_report=dict(mode="PAPER_ONLY",production_applied=False,buy_approved=False,
             as_of=self.at,observed_markets=1,observations=[dict(pair="AUSD",price=1.,
             observed_at=self.at,source="kraken_public_ticker_client_observed",
             spread_bps=10.,notional_24h_usd=150000.)])
        self.ledger["runs"][-1].update(report_sha256=canonical_digest(self.source_report),observation_count=1)
        self.p=dict(pair="AUSD",run_id="ledger-run",batch_id="batch",
                    model_version=m["version"],model_available_utc=self.ready,
                    feature_asof_utc=self.at,entry_price=1.,shadow_score=2.,
                    shadow_rank=1,shadow_top_k=True,baseline_watch=False,
                    liquidity_qualified=False,quote_observed_at=self.at,
                    recorded_at_utc="2026-12-01T12:01:00Z",
                    entry_utc="2026-12-01T12:01:00Z",
                    recording_scope="TIMELY_RECORDED_QUOTE_REFERENCE")
        self.p["prediction_id"]=canonical_digest(["batch","AUSD"])
        self.observed=dict(ledger_run_id="ledger-run",ledger_generation=10,
            evaluation_asof_utc=self.at, continuity_state=dict(shadow_predictions=[deepcopy(self.p)]),
            prospective_shadow=dict(prospective_snapshot=dict(scope=SCOPE,production_applied=False,
                promotion_authorized=False,model_version=m["version"],batch_id="batch",predictions=[self.p])))

    def produce(self):
        return compact_shadow_watch(self.observed,self.writer,self.ledger,self.model,self.ready,
                                    source_report=self.source_report)

    def test_exact_current_quote_and_immutable_prediction(self):
        a=self.produce()
        self.assertEqual(a["candidates"][0]["price_reference_usd"],1.)
        self.assertFalse(a["liquidity_qualified"])
        self.ledger["observations"][0]["price"]=2.
        with self.assertRaisesRegex(ValueError,"quote"):
            self.produce()

    def test_repeated_replay_cannot_refresh_original_timestamp(self):
        self.p["recorded_at_utc"]="2026-12-01T12:30:00Z"
        self.p["recording_scope"]="ASOF_REPLAY_ONLY"
        a=self.produce()
        self.assertEqual(a["candidates"][0]["recorded_at_utc"],"2026-12-01T12:01:00Z")
        self.observed["continuity_state"]["shadow_predictions"][0]["recording_scope"]="ASOF_REPLAY_ONLY"
        self.assertEqual(self.produce()["status"],"NO_TIMELY_CANDIDATES")

    def test_report_checksum_and_low_notional_remain_explicit(self):
        self.assertTrue(self.produce()["candidates"][0]["source_ticker_screen_pass"])
        self.source_report["observations"][0]["notional_24h_usd"]=62923.6
        with self.assertRaisesRegex(ValueError,"exact ledger run"):
            self.produce()
        self.ledger["runs"][-1]["report_sha256"]=canonical_digest(self.source_report)
        row=self.produce()["candidates"][0]
        self.assertFalse(row["source_ticker_screen_pass"])
        self.assertEqual(row["source_ticker_screen_reasons"],["NOTIONAL_BELOW_100000_USD"])
        self.assertEqual(row["rank"],1)
        self.assertFalse(row["liquidity_qualified"])
        absent=compact_shadow_watch(self.observed,self.writer,self.ledger,self.model,self.ready)
        self.assertEqual(absent["reason"],"NO_SOURCE_TICKER_REPORT")

    def test_ineligible_or_changed_model(self):
        self.model["model"]["training_end_utc"]="2026-12-01T00:00:00Z"
        with self.assertRaisesRegex(ValueError,"model"):
            self.produce()

    def test_delivery_freshness_and_lag(self):
        watch=self.produce()
        run=dict(id=8,head_branch="main",event="workflow_dispatch",head_sha="c"*40)
        job=dict(name="market-wide-shadow-learning",run_id=8,head_sha="c"*40,
                 status="completed",conclusion="success")
        artifact=dict(name="market-wide-learning-continuity-main-8",expired=False,
                      workflow_run=dict(id=8,head_branch="main",head_sha="c"*40))
        source=dict(self.writer,schema=2,status="SUCCESS_PAPER_ONLY",
                    publication_mode="ATOMIC_LEDGER_RESULTS",remote_readback_verified=True,
                    production_applied=False,buy_approved=False)
        writer=dict(id=9,head_branch="main",head_sha="a"*40,status="completed",conclusion="success")
        receipt=dict(schema="market_wide_learning_receipt_v1",learning_scope="main",
            production_applied=False,promotion_authorized=False,writer_run_id="9",source_sha="a"*40,
            ledger_generation=10,ledger_sha256="b"*64,evaluation_asof_utc=self.at,
            active_model_version=self.model["model"]["version"],shadow_watch=watch)
        receipt["digest"]=canonical_digest(receipt)
        def verify(at,delivered=source):
            return verify_shadow_watch_delivery(receipt,run,job,artifact,source,writer,delivered,
                                                delivered_at=at)
        current=verify("2026-12-01T12:05:00Z")
        self.assertEqual(len(current["candidates"]),1)
        self.assertTrue(current["candidates"][0]["source_ticker_screen_pass"])
        self.assertEqual(verify("2026-12-01T12:10:01Z")["status"],"STALE_SHADOW_WATCH")
        self.assertEqual(verify("2026-12-01T12:00:30Z")["candidates"],[])
        newer=dict(source,ledger_generation=11,as_of="2026-12-01T12:02:00Z")
        self.assertEqual(verify("2026-12-01T12:05:00Z",newer)["status"],"LAGGING")
        receipt["shadow_watch"]["candidates"][0]["price_reference_usd"]=3.
        with self.assertRaisesRegex(ValueError,"receipt"):
            verify("2026-12-01T12:05:00Z")


if __name__=="__main__":
    unittest.main()
