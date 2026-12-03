"""Real Git fixture tests for filtered ledger fetch and fail-closed ancestry."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from paper_pov import git_ledger_fetch as f

HEAD = "a" * 40
CHECKPOINT = "b" * 40


class BoundedFetchTests(unittest.TestCase):
    @patch.object(f, "_required_blob")
    @patch.object(f, "_packed_layout", return_value=False)
    @patch.object(f, "_git")
    def test_legacy_uses_filtered_bounded_ancestry(self, git, layout, required):
        git.side_effect = [b"", (HEAD+"\n").encode()]
        self.assertEqual(f.fetch_bounded(), HEAD)
        self.assertIn("--depth=4096", git.call_args_list[0].args)
        self.assertIn(f.BLOB_FILTER, git.call_args_list[0].args)
        self.assertEqual(git.call_args_list[0].kwargs["timeout"],300)
        required.assert_called_once_with(HEAD,f.LEGACY,300)

    @patch.object(f, "_checkpoint_needs_fetch", return_value=False)
    @patch.object(f, "_required_blob")
    @patch.object(f, "_packed_layout", side_effect=[True,True])
    @patch.object(f, "_git")
    def test_packed_checkpoint_uses_packed_files_not_legacy(self, git, layout, required, needs):
        manifest=json.dumps({"checkpoint":{"git_commit":CHECKPOINT}}).encode()
        git.side_effect=[b"", (HEAD+"\n").encode(), manifest, b""]
        self.assertEqual(f.fetch_bounded(fetch_timeout=600),HEAD)
        self.assertIn(("merge-base","--is-ancestor",CHECKPOINT,HEAD),
                      [c.args for c in git.call_args_list])
        self.assertIn((CHECKPOINT,f.SNAPSHOT,600),[c.args for c in required.call_args_list])
        self.assertNotIn((CHECKPOINT,f.LEGACY,600),[c.args for c in required.call_args_list])
        needs.assert_called_once_with(CHECKPOINT)

    @patch.object(f,"_has_blob_path",side_effect=[True,False])
    def test_partial_migration_fails_closed(self, has):
        with self.assertRaisesRegex(ValueError,"Partially migrated"):
            f._packed_layout(HEAD)

    @patch.object(f,"_git",side_effect=subprocess.CalledProcessError(1,["git","ls-tree"]))
    def test_tree_read_failure_is_not_absence(self,git):
        with self.assertRaises(subprocess.CalledProcessError):
            f._packed_layout(HEAD)

    @patch.object(f, "_git")
    @patch.object(f.subprocess, "run")
    def test_checkpoint_boundary_detection(self, run, git):
        with tempfile.TemporaryDirectory() as directory:
            shallow=Path(directory)/"shallow"
            git.return_value=str(shallow).encode()+b"\n"
            run.return_value=subprocess.CompletedProcess([],1,b"",b"")
            self.assertTrue(f._checkpoint_needs_fetch(CHECKPOINT))
            git.assert_not_called()
            run.return_value=subprocess.CompletedProcess([],0,b"",b"")
            self.assertFalse(f._checkpoint_needs_fetch(CHECKPOINT))
            shallow.write_text(CHECKPOINT+"\n")
            self.assertTrue(f._checkpoint_needs_fetch(CHECKPOINT))

    def test_real_git_keeps_ancestry_and_defers_obsolete_large_blob(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            src=root/"source"
            dst=root/"consumer"
            src.mkdir(); dst.mkdir()
            def git(repo,*args):
                return subprocess.check_output(["git","-C",str(repo),*args],
                                               stderr=subprocess.STDOUT).decode().strip()
            git(src,"init","-q","-b","paper-proof-ledger")
            git(src,"config","user.email","fixture@example.invalid")
            git(src,"config","user.name","fixture")
            git(src,"config","uploadpack.allowFilter","true")
            git(src,"config","uploadpack.allowAnySHA1InWant","true")
            (src/f.LEGACY).write_text("legacy fixture")
            (src/"obsolete.bin").write_bytes(os.urandom(1100000))
            git(src,"add","."); git(src,"commit","-qm","legacy")
            genesis=git(src,"rev-parse","HEAD")
            old_blob=git(src,"rev-parse","HEAD:obsolete.bin")
            (src/"obsolete.bin").unlink()
            (src/f.MANIFEST).write_text(json.dumps({"checkpoint":{"git_commit":genesis}}))
            (src/f.SNAPSHOT).write_bytes(os.urandom(1100000))
            (src/f.CHECKPOINT_FILE).write_text("legacy fixture")
            git(src,"add","-A"); git(src,"commit","-qm","packed")
            origin=git(src,"rev-parse","HEAD")
            (src/f.MANIFEST).write_text(json.dumps({"checkpoint":{"git_commit":origin}}))
            (src/f.SNAPSHOT).write_bytes(os.urandom(1100000))
            (src/f.CHECKPOINT_FILE).write_bytes(os.urandom(1100000))
            git(src,"add","-A"); git(src,"commit","-qm","rollover")
            tip=git(src,"rev-parse","HEAD")
            git(dst,"init","-q")
            git(dst,"remote","add","origin",src.as_uri())
            previous=Path.cwd()
            try:
                os.chdir(dst)
                self.assertEqual(f.fetch_bounded(),tip)
                git(dst,"merge-base","--is-ancestor",genesis,tip)
                missing=git(dst,"rev-list","--objects","--missing=print",f.REMOTE_REF)
                self.assertIn("?"+old_blob,missing.splitlines())
                self.assertEqual(git(dst,"config","--get","remote.origin.promisor"),"true")
                # Required current and checkpoint snapshots are already local.
                for commit,path in ((tip,f.SNAPSHOT),(tip,f.CHECKPOINT_FILE),(origin,f.SNAPSHOT)):
                    self.assertNotIn("?"+git(src,"rev-parse",commit+":"+path),missing.splitlines())
            finally:
                os.chdir(previous)


    @patch.object(f,"_checkpoint_needs_fetch",return_value=True)
    @patch.object(f,"_required_blob")
    @patch.object(f,"_packed_layout",side_effect=[True,False])
    @patch.object(f,"_git")
    def test_missing_checkpoint_refetch_preserves_depth(self,git,layout,required,needs):
        manifest=json.dumps({"checkpoint":{"git_commit":CHECKPOINT}}).encode()
        git.side_effect=[b"", (HEAD+"\n").encode(), manifest,b"",b""]
        self.assertEqual(f.fetch_bounded(),HEAD)
        self.assertIn(("fetch","--no-tags","--depth=4096",f.BLOB_FILTER,"origin",CHECKPOINT),
                      [c.args for c in git.call_args_list])
        self.assertIn((CHECKPOINT,f.LEGACY,300),[c.args for c in required.call_args_list])

    @patch.object(f,"_required_blob")
    @patch.object(f,"_packed_layout",return_value=True)
    @patch.object(f,"_git")
    def test_malformed_checkpoint_fails_before_fetch(self,git,layout,required):
        git.side_effect=[b"", (HEAD+"\n").encode(),b'{"checkpoint":{"git_commit":"bad"}}']
        with self.assertRaisesRegex(ValueError,"Invalid segmented checkpoint"):
            f.fetch_bounded()
        self.assertEqual(len(git.call_args_list),3)

    def test_timeout_bounds(self):
        for bad in (119,601,True):
            with self.assertRaises(ValueError):
                f.fetch_bounded(fetch_timeout=bad)


if __name__ == "__main__":
    unittest.main()
