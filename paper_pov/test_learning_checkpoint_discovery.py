import unittest
from subprocess import CalledProcessError
from paper_pov.learning_checkpoint_discovery import discover


class CheckpointDiscoveryTests(unittest.TestCase):
    def run_row(self,n,branch="main",status="completed",conclusion="success"):
        return dict(id=n,head_branch=branch,head_sha="a"*40,status=status,conclusion=conclusion)

    def fake_api(self,runs,artifacts,owners):
        calls=[]
        def api(path):
            calls.append(path)
            if "/workflows/" in path:
                return dict(workflow_runs=runs,total_count=len(runs))
            n=int(path.split("/")[2])
            if "/artifacts?" in path:
                rows=artifacts.get(n,[])
                return dict(artifacts=rows,total_count=len(rows))
            if "/jobs?" in path:
                rows=owners.get(n,[])
                return dict(jobs=rows,total_count=len(rows))
            raise AssertionError(path)
        return api,calls

    def artifact(self,n,kind="learning",branch="main",expired=False):
        prefix=("market-wide-learning-continuity-"+("main" if branch=="main" else "pr")+"-"
                if kind=="learning" else "historical-trade-batch-")
        return dict(name=prefix+str(n),expired=expired,
                    workflow_run=dict(id=n,head_branch=branch,head_sha="a"*40))

    def owner(self,n,kind="learning",conclusion="success"):
        return dict(name="market-wide-shadow-learning" if kind=="learning" else "historical-trade-recovery-pilot",
                    run_id=n,head_sha="a"*40,status="completed",conclusion=conclusion)

    def test_latest_owner_success_even_if_other_jobs_running(self):
        api,calls=self.fake_api([self.run_row(9),self.run_row(8,status="in_progress"),self.run_row(7)],
                                {8:[self.artifact(8)],7:[self.artifact(7)]},
                                {8:[self.owner(8)],7:[self.owner(7)]})
        self.assertEqual(discover(api,"main","learning",9),"8")
        self.assertEqual(len(calls),3)
        self.assertIn("branch=main",calls[0])
        self.assertIn("name=market-wide-learning-continuity-main-8",calls[1])

    def test_skip_expired_failed_and_cross_branch_never_accepted(self):
        api,_=self.fake_api([self.run_row(8),self.run_row(7),self.run_row(6)],
                            {8:[self.artifact(8,expired=True)],7:[self.artifact(7)],6:[self.artifact(6)]},
                            {7:[self.owner(7,conclusion="failure")],6:[self.owner(6)]})
        self.assertEqual(discover(api,"main","learning",9),"6")
        api,_=self.fake_api([self.run_row(8,branch="other")],{}, {})
        with self.assertRaisesRegex(ValueError,"provenance"):
            discover(api,"main","learning",9)

    def test_trade_owner_current_only_for_research_consumer(self):
        api,_=self.fake_api([self.run_row(9),self.run_row(8)],
                            {9:[self.artifact(9,"trades")],8:[self.artifact(8,"trades")]},
                            {9:[self.owner(9,"trades")],8:[self.owner(8,"trades")]})
        self.assertEqual(discover(api,"main","trades",9),"8")
        self.assertEqual(discover(api,"main","trades",9,include_current=True),"9")

    def test_old_pr_compatibility_never_main_fallback(self):
        for branch,expected in (("research/old","8"),("main","")):
            api,_=self.fake_api([self.run_row(8,branch=branch)],
                                {8:[self.artifact(8,branch=branch)]},{})
            self.assertEqual(discover(api,branch,"learning",9),expected)

    def test_rate_limit_is_not_empty_history(self):
        def api(path):
            raise CalledProcessError(1,["gh","api",path])
        with self.assertRaises(CalledProcessError):
            discover(api,"main","learning",9)

    def test_incomplete_inventory_fails_closed(self):
        with self.assertRaisesRegex(ValueError,"Incomplete"):
            discover(lambda _:dict(workflow_runs=[],total_count=1),"main","learning",9)
