import unittest
from datetime import datetime, timedelta, timezone
from paper_pov.prospective_calibration import evaluate_prospective_calibration

START=datetime(2026,11,1,tzinfo=timezone.utc)

def rows():
    predictions, outcomes = [], []
    # 240 first-window calibration anchors, 120 later test anchors.
    # No outcome can influence the fixed time split or score-bin cuts.
    for block, offset, count in (("cal",0,240),("embargo",24,40),("test",60,120)):
        for i in range(count):
            t=START+timedelta(hours=offset,minutes=i)
            score=float(i%10)
            key=f"{block}-{i}"
            p=dict(prediction_id=key,pair=f"P{i}",run_id=key,batch_id=key,
                   model_version="M",recording_scope="TIMELY_RECORDED_QUOTE_REFERENCE",
                   entry_utc=t.isoformat(),recorded_at_utc=t.isoformat(),
                   quote_observed_at=t.isoformat(),feature_asof_utc=t.isoformat(),
                   model_available_utc=(START-timedelta(hours=1)).isoformat(),
                   shadow_score=score,liquidity_qualified=False)
            predictions.append(p)
            outcomes.append(dict(prediction_id=key,pair=p["pair"],entry_utc=p["entry_utc"],
                   horizon_hours=48,label_mature_utc=(t+timedelta(hours=48)).isoformat(),
                   coverage_complete=True,outcome_status="MATURE",hit=score>=8))
    return predictions,outcomes

def run(p,o,asof=START+timedelta(hours=120)):
    return evaluate_prospective_calibration(p,o,active_version="M",by_version={},
           evaluation_asof_utc=asof.isoformat())["active"]

class ProspectiveCalibrationTests(unittest.TestCase):
    def test_fixed_calibration_embargo_and_heldout_reliability(self):
        p,o=rows()
        x=run(p,o)
        self.assertEqual(x["status"],"DESCRIPTIVE_HELDOUT_RELIABILITY_EVALUATED")
        self.assertEqual(x["calibration"]["complete"],240)
        self.assertEqual(x["test"]["complete"],120)
        self.assertEqual(x["embargo_anchors"],40)
        self.assertLess(x["brier"],x["baseline_brier"])
        self.assertLess(x["log_loss"],x["baseline_log_loss"])
        self.assertFalse(x["calibrated_probability"])
        self.assertFalse(x["promotion_authorized"])
        # Changing heldout labels cannot change fitted cutpoints or estimates.
        for y in o:
            if y["prediction_id"].startswith("test"):
                y["hit"]=not y["hit"]
        z=run(p,o)
        self.assertEqual(x["score_bin_cutpoints"],z["score_bin_cutpoints"])
        self.assertEqual([b["estimated_frequency"] for b in x["bins"]],
                         [b["estimated_frequency"] for b in z["bins"]])
        self.assertGreater(z["brier"],x["brier"])

    def test_incomplete_labels_abstain(self):
        p,o=rows()
        for y in o:
            if y["prediction_id"].startswith("test"):
                y.update(coverage_complete=False,hit=None,outcome_status="MISSING_CANDLES")
        x=run(p,o)
        self.assertEqual(x["status"],"INSUFFICIENT_TEST_EVIDENCE")
        self.assertEqual(x["test"]["unknown_mature"],120)
        self.assertNotIn("brier",x)

    def test_immature_window_does_not_fit(self):
        p,o=rows()
        now=START+timedelta(hours=10)
        p=[x for x in p if datetime.fromisoformat(x["entry_utc"])<=now]
        x=run(p,[],now)
        self.assertEqual(x["status"],"CALIBRATION_WINDOW_NOT_MATURE")
        self.assertNotIn("brier",x)

    def test_earliest_writer_batch_is_outcome_blind(self):
        p,o=rows()
        a=dict(p[0],prediction_id="repeat",batch_id="later",
               recorded_at_utc=(START+timedelta(minutes=1)).isoformat(),
               entry_utc=(START+timedelta(minutes=1)).isoformat())
        p.append(a)
        self.assertEqual(run(p,o)["calibration"]["anchors"],240)

    def test_invalid_mature_label_fails_closed(self):
        p,o=rows()
        o[0]["label_mature_utc"]=START.isoformat()
        with self.assertRaisesRegex(ValueError,"complete 48h"):
            run(p,o)

    def test_model_version_not_pooled(self):
        p,o=rows()
        p[0]["model_version"]="other"
        self.assertEqual(run(p,o)["calibration"]["anchors"],239)

if __name__=="__main__":
    unittest.main()
