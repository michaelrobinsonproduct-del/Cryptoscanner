import unittest
from datetime import datetime,timedelta,timezone
from paper_pov.actual_legacy_alert_replay import prepare
from paper_pov.legacy_market_event_census import census,cluster,first_crossing,crossing_status

class EventCensusTests(unittest.TestCase):
    def test_gap_and_crossing_cluster(self):
        t=datetime(2026,10,10,tzinfo=timezone.utc)
        times=[t,t+timedelta(minutes=30),t+timedelta(minutes=90)]
        self.assertIsNone(first_crossing(t,1,(times,[(x,p,p) for x,p in zip(times,[1,1,1.4])])))
        rows=[{"at":t,"cross":t+timedelta(hours=h)} for h in (1,2,49)]
        self.assertEqual([len(x) for x in cluster(rows)],[2,1])

    def test_unknown_is_not_a_complete_negative(self):
        t=datetime(2026,10,10,tzinfo=timezone.utc)
        times=[t+timedelta(minutes=30*i) for i in range(97)]
        rows=[(x,1,1) for x in times]
        self.assertEqual(crossing_status(t,1,(times,rows)),("complete_no_crossing",None))
        self.assertEqual(crossing_status(t,1,(times[:-2],rows[:-2])),("unknown_gap",None))
        self.assertEqual(crossing_status(t,1,([],[])),("unknown_gap",None))

    def test_market_census_includes_underfilled_alert_batches(self):
        t=datetime(2026,10,10,tzinfo=timezone.utc)
        rows=[]
        for i in range(110):
            quotes=[dict(pair=f"P{n}",price=1.4 if n==6 and i>=8 else 1,
                         bid=1.4 if n==6 and i>=8 else 1,score=90-n,
                         spread_bps=10,move24_pct=1) for n in range(7)]
            rows.append((str(i),t+timedelta(minutes=30*i),
                         dict(market_quotes=quotes,watch=[],engine="old")))
        result=census(*prepare(rows))
        self.assertEqual(result["equal_budget_batches"],0)
        self.assertEqual(result["distinct_crossing_clusters"],0)
        a=result["market_coverage_audit"]
        self.assertGreater(a["all_mature_spread_qualified_anchors"],0)
        self.assertEqual(a["all_observed_distinct_crossing_clusters"],1)
        self.assertEqual(a["all_observed_clusters_without_equal_budget_anchor"],1)
        self.assertEqual(a["all_observed_clusters_without_equal_budget_early_anchor"],1)
        self.assertEqual(a["all_mature_spread_qualified_anchors"],sum(a["all_mature_anchor_outcome_status"].values()))

    def test_full_market_missed_event_and_early_alert(self):
        t=datetime(2026,10,10,tzinfo=timezone.utc)
        rows=[]
        for i in range(110):
            q=[]
            for n in range(7):
                price=1.4 if n==6 and i>=8 else 1
                q.append(dict(pair=f"P{n}",price=price,bid=price,score=90-n,
                              spread_bps=10,move24_pct=1))
            # One actual alert on the mover before its surge; other strategies miss.
            watch=[dict(pair=f"P{n}") for n in ([6,0,1,2,3] if i==2 else range(5))]
            rows.append((str(i),t+timedelta(minutes=30*i),dict(market_quotes=q,watch=watch,engine="old")))
        scans,history=prepare(rows)
        result=census(scans,history)
        self.assertEqual(result["distinct_crossing_clusters"],1)
        self.assertEqual(result["strategy_metrics"]["actual_old_watch"]["early_events_detected"],1)
        self.assertEqual(result["strategy_metrics"]["old_raw_gate"]["events_missed"],1)
        self.assertFalse(result["measured_lift_verified"])

if __name__=="__main__":
    unittest.main()
