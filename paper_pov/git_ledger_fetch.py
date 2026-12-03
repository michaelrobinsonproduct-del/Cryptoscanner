"""Bounded read-only Git fetch for legacy and segmented paper ledger audits.

Keep commit/tree ancestry intact while deferring large historical blobs.
Required objects are fetched on demand by Git; missing evidence is fatal.
Never write the remote ledger or change a verification requirement.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
import time

REMOTE_REF = "refs/remotes/origin/paper-proof-ledger"
SOURCE_REF = "refs/heads/paper-proof-ledger"
SHA = re.compile(r"[0-9a-f]{40}\Z")
MAX_MANIFEST_BYTES = 8_000_000
MAX_ANCESTRY_DEPTH = 4096
BLOB_FILTER = "--filter=blob:limit=1048576"
MANIFEST = "paper-segment-manifest.json"
SNAPSHOT = "paper-ledger.packed.json"
CHECKPOINT_FILE = "paper-ledger.checkpoint.json"
LEGACY = "paper-ledger.json"


def _git(*args, timeout=120):
    return subprocess.run(["git", *args], check=True, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=timeout).stdout


def _checkpoint_needs_fetch(checkpoint):
    """Preserve existing ancestry; do not turn an ancestor into a shallow tip."""
    present = subprocess.run(
        ["git", "cat-file", "-e", checkpoint + "^{commit}"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
    if present.returncode != 0:
        return True
    shallow_path = _git("rev-parse", "--git-path", "shallow").decode().strip()
    if not shallow_path:
        raise ValueError("Cannot inspect Git shallow boundary")
    path = Path(shallow_path)
    return path.is_file() and checkpoint in path.read_text().splitlines()


def _has_blob_path(commit, path):
    """Inspect the exact Git tree, not availability of a deferred blob.

    A failed lazy fetch must never look like a missing manifest/legacy layout.
    """
    raw = _git("ls-tree", "--full-tree", commit, "--", path)
    if not raw:
        return False
    fields = raw.rstrip(b"\n").split(b"\t")
    if (len(fields) != 2 or fields[1] != path.encode()
            or len(fields[0].split()) != 3
            or fields[0].split()[0] not in (b"100644", b"100755")
            or fields[0].split()[1] != b"blob"):
        raise ValueError("Invalid ledger tree path: " + path)
    return True


def _packed_layout(commit):
    has_manifest = _has_blob_path(commit, MANIFEST)
    has_snapshot = _has_blob_path(commit, SNAPSHOT)
    if has_manifest != has_snapshot:
        raise ValueError("Partially migrated Git ledger")
    return has_manifest


def _required_blob(commit, path, timeout):
    if not _has_blob_path(commit, path):
        raise ValueError("Required ledger blob absent: " + path)
    # cat-file -e on a promisor remote materializes the exact content-addressed
    # blob. Give this bounded network operation the fetch timeout, not the
    # later local-only verification command's shorter timeout.
    _git("cat-file", "-e", commit + ":" + path, timeout=timeout)


def fetch_bounded(*, fetch_timeout=300):
    if type(fetch_timeout) is not int or not 120 <= fetch_timeout <= 600:
        raise ValueError("Invalid bounded fetch timeout")
    start = time.monotonic()
    # Fetch the SAME bounded ancestry, but avoid downloading every obsolete
    # full ledger snapshot. Git records a promisor remote and retrieves
    # required omitted blobs by their exact object IDs.
    _git("fetch", "--no-tags", "--depth=" + str(MAX_ANCESTRY_DEPTH), BLOB_FILTER,
         "origin", SOURCE_REF + ":" + REMOTE_REF, timeout=fetch_timeout)
    head = _git("rev-parse", REMOTE_REF).decode().strip()
    if not SHA.fullmatch(head):
        raise ValueError("Invalid fetched ledger head")
    print("PAPER_LEDGER_ANCESTRY_FETCH_SECONDS=%.3f" % (time.monotonic()-start), flush=True)
    if _packed_layout(head):
        _required_blob(head, MANIFEST, fetch_timeout)
        raw = _git("show", head + ":" + MANIFEST)
        if len(raw) > MAX_MANIFEST_BYTES:
            raise ValueError("Oversized segmented ledger manifest")
        try:
            checkpoint = json.loads(raw)["checkpoint"]["git_commit"]
        except (ValueError, KeyError, TypeError) as exc:
            raise ValueError("Invalid segmented checkpoint manifest") from exc
        if not isinstance(checkpoint, str) or not SHA.fullmatch(checkpoint) or checkpoint == head:
            raise ValueError("Invalid segmented checkpoint commit")
        if _checkpoint_needs_fetch(checkpoint):
            _git("fetch", "--no-tags", "--depth=" + str(MAX_ANCESTRY_DEPTH), BLOB_FILTER,
                 "origin", checkpoint, timeout=fetch_timeout)
        _git("merge-base", "--is-ancestor", checkpoint, head)
        _required_blob(head, SNAPSHOT, fetch_timeout)
        _required_blob(head, CHECKPOINT_FILE, fetch_timeout)
        # A rolled-over checkpoint has its own packed manifest/snapshot.
        # Do not mistake a leftover legacy file for its authenticated state.
        if _packed_layout(checkpoint):
            _required_blob(checkpoint, MANIFEST, fetch_timeout)
            _required_blob(checkpoint, SNAPSHOT, fetch_timeout)
        else:
            _required_blob(checkpoint, LEGACY, fetch_timeout)
    else:
        _required_blob(head, LEGACY, fetch_timeout)
    print("PAPER_LEDGER_REQUIRED_FETCH_SECONDS=%.3f" % (time.monotonic()-start), flush=True)
    return head


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch-timeout", type=int, default=300)
    args = parser.parse_args()
    print("PAPER_BOUNDED_LEDGER_HEAD=" + fetch_bounded(fetch_timeout=args.fetch_timeout))
