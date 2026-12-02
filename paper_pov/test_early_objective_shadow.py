import unittest
from datetime import datetime, timedelta, timezone
from paper_pov.early_objective_shadow import early_label, interaction_features, learned_replay, historical_context, common_event_metrics


class EarlyObjectiveTests(unittest.TestCase):
    def features(self,m=.01):
        return dict(momentum_5m=.01,momentum_15m=.01,momentum_60m=m,
                    volume_accel=3.,trade_accel=2.,volatility_60m=.005)

    def test_complete_early_objective_and_unknowns(self):
        p=dict(features=self.features())
        o=dict(coverage_complete=True,hit=True,observed_lead_hours_upper_bound=6)
        self.assertTrue(early_label(p,o))
        self.assertFalse(early_label(dict(features=self.features(.1)),o))
        self.assertIsNone(early_label(p,dict(o,coverage_complete=False)))
        self.assertIsNone(early_label(p,dict(o,observed_lead_hours_upper_bound=None)))
        self.assertFalse(early_label(p,dict(o,hit=False)))
        self.assertFalse(early_label(p,dict(o,observed_lead_hours_upper_bound=1)))
        self.assertGreater(interaction_features(self.features())["activity_x_quiet"],
                           interaction_features(self.features(.2))["activity_x_quiet"])

    def test_context_uses_only_exact_prior_references_and_same_time_markets(self):
        start=datetime(2026,1,1,tzinfo=timezone.utc)
        at=lambda h:(start+timedelta(hours=h)).isoformat()
        def p(key,pair,h,price,m=.01):
            return dict(prediction_id=key,pair=pair,entry_utc=at(h),feature_asof_utc=at(h),
                        entry_price=price,features=self.features(m))
        rows=[p("old","A",0,100),p("six","A",18,105),p("now","A",24,110,.03)]
        rows.extend(p("peer"+str(i),"P"+str(i),24,200,.01) for i in range(9))
        before=historical_context(rows)["now"]
        self.assertAlmostEqual(before["return_6h"],110/105-1)
        self.assertAlmostEqual(before["return_24h"],.1)
        self.assertAlmostEqual(before["relative_momentum_60m"],.02)
        self.assertEqual(before["has_cross_section"],1)
        after=historical_context(rows+[p("future","A",30,9999)])["now"]
        self.assertEqual(before,after)
        missing=historical_context([p("near","A",17,105),rows[2]])["now"]
        self.assertEqual(missing["has_6h_reference"],0)
        self.assertEqual(missing["return_6h"],0)
        self.assertEqual(missing["has_cross_section"],0)


    def test_fit_chronological_and_preserves_unlabeled_holdout(self):
        start=datetime(2026,1,1,tzinfo=timezone.utc)
        at=lambda d:(start+timedelta(days=d)).isoformat()
        rows=[]; outcomes=[]
        for k,day,m,hit in (("a",0,.01,True),("b",0,.2,False),
                              ("c",5,.01,True),("d",5,.2,False)):
            rows.append(dict(prediction_id=k,entry_utc=at(day),feature_asof_utc=at(day),
                             features=self.features(m)))
            outcomes.append(dict(prediction_id=k,horizon_hours=48,label_mature_utc=at(day+2),
                                 coverage_complete=True,hit=hit,observed_lead_hours_upper_bound=6))
        outcomes[-1].update(coverage_complete=False,hit=None)
        report=learned_replay(rows,outcomes,[(rows[2:],["d"],["c"])],
                              training_end_utc=at(3),holdout_start_utc=at(5))
        for model in report["models"].values():
            self.assertEqual(model["training_count"],2)
            self.assertEqual(model["holdout_count"],2)
        self.assertEqual(report["metrics"]["baseline"]["unknown"],1)
        self.assertEqual(report["metrics"]["baseline"]["paired_alerts_each"],0)
        self.assertEqual(report["metrics"]["learned_early_objective"]["early_hits"],1)
        self.assertFalse(report["production_applied"])
        with self.assertRaisesRegex(ValueError,"purge"):
            learned_replay(rows,outcomes,[],training_end_utc=at(3),holdout_start_utc=at(4))

    def test_common_event_replay_counts_unique_early_opportunities(self):
        start=datetime(2026,1,1,tzinfo=timezone.utc)
        at=lambda h:(start+timedelta(hours=h)).isoformat()
        def p(key,pair,h):
            return dict(prediction_id=key,pair=pair,entry_utc=at(h),features=self.features())
        def o(h):
            return dict(coverage_complete=True,hit=True,observed_crossing_candle_close_utc=at(h))
        a,b,c,d,e,f,g=[p(*args) for args in (("a","A",0),("b","A",1),("c","B",1),
                  ("d","D",0),("e","E",2),("f","F",2),("g","G",3))]
        labels={"a":o(5),"b":o(5.5),"c":o(10),"d":dict(coverage_complete=True,hit=False),
                "e":dict(coverage_complete=False,hit=None),"f":o(2.05),"g":o(8)}
        batches=[([a,d],{"baseline":["a"],"learned":["d"]}),
                 ([b,c],{"baseline":["b"],"learned":["c"]}),
                 ([e,f],{"baseline":["e"],"learned":["f"]}),
                 ([g],{"baseline":["g"]})]
        r=common_event_metrics(batches,labels,("baseline","learned"))
        self.assertEqual(r["common_batches"],3)
        self.assertEqual(r["excluded_batches_missing_model"],1)
        self.assertEqual(r["known_events"],3)
        self.assertEqual(r["early_opportunities"],2)
        self.assertEqual(r["metrics"]["baseline"]["detected_events"],1)
        self.assertEqual(r["metrics"]["baseline"]["early_events"],1)
        self.assertEqual(r["metrics"]["baseline"]["unknown_alerts"],1)
        self.assertEqual(r["metrics"]["learned"]["known_false_alerts"],1)
        self.assertEqual(r["metrics"]["learned"]["detected_events"],1)
        self.assertEqual(r["metrics"]["learned"]["missed_early_opportunities"],1)
        self.assertFalse(r["measured_lift_verified"])

    def test_partial_crossings_remain_separate_from_confirmed_early_labels(self):
        start=datetime(2026,1,1,tzinfo=timezone.utc)
        at=lambda h:(start+timedelta(hours=h)).isoformat()
        def p(k,pair,h):
            return dict(prediction_id=k,pair=pair,entry_utc=at(h),features=self.features())
        a,b,c,d,e,f=[p(*args) for args in (("a","A",0),("b","B",0),("c","A",1),
                   ("d","C",1),("e","D",2),("f","E",2))]
        def partial(h):
            return dict(coverage_complete=False,hit=None,crossing_evidence="PARTIAL_WINDOW",
                        observed_crossing_candle_close_utc=at(h))
        labels={"a":dict(coverage_complete=True,hit=True,observed_crossing_candle_close_utc=at(5)),
                "b":partial(8),"c":partial(5.5),"d":dict(coverage_complete=True,hit=False),
                "e":partial(60),"f":dict(coverage_complete=False,hit=None)}
        batches=[([a,b],{"baseline":["a"],"learned":["b"]}),
                 ([c,d],{"baseline":["d"],"learned":["c"]}),
                 ([e,f],{"baseline":["e"],"learned":["f"]})]
        complete=common_event_metrics(batches,labels,("baseline","learned"))
        self.assertEqual(complete["known_events"],1)
        self.assertEqual(complete["metrics"]["learned"]["early_events"],0)
        r=common_event_metrics(batches,labels,("baseline","learned"),include_partial=True)
        self.assertEqual(r["observed_crossing_clusters"],2)
        self.assertEqual(r["partial_only_clusters"],1)
        self.assertEqual(r["mixed_clusters"],1)
        self.assertEqual(r["partial_positive_anchors"],2)
        self.assertEqual(r["positive_anchors_missing_event_timing"],1)
        self.assertEqual(r["metrics"]["learned"]["observed_clusters_detected"],2)
        self.assertEqual(r["metrics"]["learned"]["quiet_lead_proxy_events"],2)
        self.assertEqual(r["metrics"]["learned"]["unknown_alerts"],3)
        self.assertEqual(r["metrics"]["learned"]["partial_observed_crossing_alerts_subset_of_unknown"],2)
        self.assertNotIn("early_events",r["metrics"]["learned"])
        self.assertNotIn("mean_lead_hours_lower_bound",r["metrics"]["learned"])
        self.assertFalse(r["measured_lift_verified"])
