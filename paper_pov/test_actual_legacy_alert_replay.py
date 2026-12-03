import unittest
from datetime import datetime, timedelta, timezone
from paper_pov.actual_legacy_alert_replay import prepare,select,outcome,summarize

class ReplayTest(unittest.TestCase):
    def test_missing_is_not_negative_and_no_lookahead(self):
        t=datetime(2026,10,10,tzinfo=timezone.utc)
        def row(i,price):
            q=[dict(pair=f"P{n}",price=price,bid=price,score=80-n,spread_bps=10,move24_pct=0) for n in range(6)]
            return str(i),t+timedelta(minutes=i),dict(market_quotes=q,watch=[dict(pair=f"P{n}") for n in range(5)],engine="old")
        scans,history=prepare([row(0,1),row(30,1),row(60,1.4),row(120,1.5)])
        picks=select(scans[1][1],scans[1][2],scans[1][3],history)
        self.assertEqual(picks["actual_old_watch"],["P0","P1","P2","P3","P4"])
        self.assertEqual(picks["old_raw_gate"],[])
        self.assertEqual(len(picks["quiet_sampled_research"]),5)
        v=outcome(t,1,history["P0"],1,scans[-1][1])
        self.assertTrue(v["complete"])
        self.assertGreater(v["peak"],30)
        v=outcome(t,1,history["P0"],2,scans[-1][1])
        self.assertFalse(v["complete"])
        self.assertIsNone(outcome(t,1,history["P0"],6,scans[-1][1]))
        self.assertFalse(summarize(scans,history)["measured_lift_verified"])

    def test_original_rank_not_replaced_and_equal_budget(self):
        t=datetime(2026,10,10,tzinfo=timezone.utc)
        rows=[]
        for i in range(6):
            q=[dict(pair=f"P{n}",price=1,bid=1,score=90-n,spread_bps=10,move24_pct=1) for n in range(6)]
            rows.append((str(i),t+timedelta(minutes=30*i),dict(market_quotes=q,
                watch=[dict(pair=f"P{n}") for n in (5,4,3,2,1)],engine="old")))
        scans,history=prepare(rows)
        picks=select(scans[1][1],scans[1][2],scans[1][3],history)
        self.assertEqual(picks["actual_old_watch"],["P5","P4","P3","P2","P1"])
        self.assertEqual(picks["old_raw_gate"],["P0","P1","P2","P3","P4"])
        m=summarize(scans,history)["by_horizon"]["1"]
        self.assertGreater(m["common_complete_batches"],0)
        self.assertEqual(m["metrics"]["actual_old_watch"]["30"]["selected"],m["common_complete_batches"]*5)

if __name__=="__main__":
    unittest.main()
