"""Real local Git fixture for exact-tree audit reuse and corruption rejection."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from paper_eval.git_chain_export import export_chain
from paper_eval.chain import verify_chain
from paper_pov import ledger, segmented_repository as repo
from paper_pov.test_ledger import synthetic, SHA


class GitChainExportTests(unittest.TestCase):
    def fixture(self,root):
        gitdir=root/"git"
        gitdir.mkdir()
        def git(*args):
            return subprocess.check_output(["git","-C",str(gitdir),*args],
                                           stderr=subprocess.STDOUT).decode().strip()
        git("init")
        git("config","user.email","fixture@example.invalid")
        git("config","user.name","fixture")
        raw=ledger.canonical(ledger.empty())
        (gitdir/"paper-ledger.json").write_bytes(raw)
        git("add","-A"); git("commit","-qm","genesis")
        genesis=git("rev-parse","HEAD")
        def apply(directory):
            for p in directory.rglob("*"):
                if p.is_file():
                    dest=gitdir/p.relative_to(directory)
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    shutil.copy2(p,dest)
            git("add","-A");git("commit","-qm","packed state")
            return git("rev-parse","HEAD")
        packed=root/"packed"
        repo.stage_migration(raw,genesis,packed)
        apply(packed)
        first=root/"first"
        repo.stage_append(packed,synthetic(0),SHA,first)
        first_sha=apply(first)
        (gitdir/"results.json").write_text("first result")
        git("add","-A");git("commit","-qm","results only")
        second=root/"second"
        repo.stage_append(first,synthetic(30),SHA,second)
        second_sha=apply(second)
        (gitdir/"results.json").write_text("second result")
        git("add","-A");git("commit","-qm","results only")
        return gitdir,git,first_sha,second_sha

    def test_exact_results_only_commits_reused_and_chain_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            gitdir,git,first,second=self.fixture(root)
            tip=git("rev-parse","HEAD")
            with patch.object(repo,"read_git_state",wraps=repo.read_git_state) as read:
                rows=export_chain(gitdir,tip,root/"export")
                self.assertEqual(read.call_count,4)  # Three distinct packed states and legacy genesis.
            entries=[{"commit":sha,"state":json.loads(path.read_bytes())} for sha,path in rows]
            self.assertEqual([e["state"]["generation"] for e in entries],[2,1,0])
            self.assertEqual(rows[0][0],tip)
            self.assertEqual(verify_chain(entries,tip)["transitions_checked"],2)

    def test_changed_packed_tree_not_reused_even_when_generation_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            gitdir,git,_,_=self.fixture(root)
            path=gitdir/repo.SNAPSHOT
            original=path.read_bytes()
            path.write_bytes(original+b" ")
            git("add","-A");git("commit","-qm","corrupt snapshot")
            # Restore exact valid bytes at the tip: an intervening corrupt
            # same-generation commit must still be independently rejected.
            path.write_bytes(original)
            git("add","-A");git("commit","-qm","restore valid snapshot")
            with self.assertRaises(ValueError):
                export_chain(gitdir,git("rev-parse","HEAD"),root/"export")
