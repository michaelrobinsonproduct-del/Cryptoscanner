import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from paper_pov.historical_trade_batch import run_batch, verified_trade_cohorts
from paper_pov.historical_trade_summary import build_summary, research_at_cutoff, validate_summary


class HistoricalTradeSummaryTest(unittest.TestCase):
    def test_raw_reconstruction_parity_and_exact_cursor_reuse(self):
        def fetch(pair,cursor):
            start=(cursor+1)//10**9
            end=start+3*86400+60
            return json.dumps({"error":[],"result":{pair:[["1","1",start+1,"b","m","",1],
                ["1","1",end,"b","m","",2]],"last":str(end*10**9)}}).encode()
        with tempfile.TemporaryDirectory() as d:
            a,b=Path(d)/"a",Path(d)/"b"
            run_batch(["ACTUSD"],a,batch_size=1,fetch_page=fetch,pause=lambda _:None)
            prior=build_summary(a,run_id="1",branch="main")
            run_batch(["ACTUSD"],b,prior=a,batch_size=1,fetch_page=fetch,pause=lambda _:None)
            from paper_pov import historical_trade_summary as module
            with patch.object(module,"recover",wraps=module.recover) as replay:
                summary=build_summary(b,run_id="2",branch="main",prior=prior,prior_run_id="1",prior_directory=a)
                self.assertEqual(replay.call_count,1)
            raw=list(verified_trade_cohorts(b))
            cutoff=datetime(2026,12,1,tzinfo=timezone.utc)
            receipts,examples,positives=research_at_cutoff(summary,cutoff,run_id="2",branch="main")
            self.assertEqual(receipts,[r for _,r in raw])
            qualified=[o for c,_ in raw for o in c["outcomes"] if o["horizon_hours"]==48
                       and o["coverage_complete"] and type(o["hit"]) is bool
                       and o["prediction_id"] in {p["prediction_id"] for p in c["anchors"] if p.get("feature_complete")}]
            self.assertEqual((examples,positives),(len(qualified),sum(o["hit"] for o in qualified)))
            with self.assertRaisesRegex(ValueError,"provenance"):
                validate_summary(summary,run_id="2",branch="research")
            summary["windows"][0]["labels"].append(["2026-11-01T00:00:00Z",True])
            with self.assertRaisesRegex(ValueError,"checksum"):
                validate_summary(summary,run_id="2",branch="main")
            path=b/prior["windows"][0]["key"]/"cursor-state.json.gz"
            path.write_bytes(path.read_bytes()+b"tamper")
            with self.assertRaisesRegex(ValueError,"Reused cursor file checksum mismatch"):
                build_summary(b,run_id="3",branch="main",prior=prior,prior_run_id="1",prior_directory=a)

    def test_cutoff_and_strict_boolean_labels(self):
        from paper_pov.shadow_learning_evidence import canonical_digest
        from paper_pov.historical_trade_batch import key_name
        from paper_pov.historical_trade_summary import SCHEMA
        window=["ACTUSD","2026-10-01T00:00:00Z","2026-10-04T00:00:00Z"]
        d=dict(schema=SCHEMA,source_run_id="1",source_branch="main",manifest_digest="a"*64,
               windows=[dict(key=key_name(window),window=window,cursor_file_sha256="b"*64,
                             cursor_state_sha256="c"*64,labels=[["2026-10-03T00:00:00Z",True],
                             ["2026-10-04T00:00:00Z",False]])],
               source_authenticated=False,production_applied=False,promotion_authorized=False)
        d["digest"]=canonical_digest(d)
        _,n,p=research_at_cutoff(d,datetime(2026,10,3,tzinfo=timezone.utc),run_id="1",branch="main")
        self.assertEqual((n,p),(1,1))
