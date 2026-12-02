"""Export the same bounded forward-audit chain without duplicate packed reads.

Only reuse a verified state when the exact ledger Git tree is unchanged and
the checkpoint still precedes the older commit. Every changed tree is
independently verified by the existing reader. No writes to the repository.
"""
import argparse
import json
from pathlib import Path
import subprocess

from paper_eval.chain import MAX_TRANSITIONS
from paper_pov import ledger, segmented_repository as repo

LEDGER_PATHS = (repo.MANIFEST, repo.SNAPSHOT, repo.CHECKPOINT, repo.SEGMENTS,
                "paper-ledger.json")


def same_packed_storage(repository, newer, older, origin):
    for sha in (newer, older, origin):
        if not repo._hex(sha,40):
            raise ValueError("Exact Git commit required")
    if origin == older:
        return False
    result = subprocess.run(
        ["git", "-C", str(repository), "diff", "--quiet", "--no-ext-diff",
         "--no-renames", newer, older, "--", *LEDGER_PATHS],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
    if result.returncode == 1:
        return False
    if result.returncode != 0:
        raise ValueError("Ledger tree comparison failed")
    # The identical manifest must also be valid at this older commit.
    repo._git(repository, "merge-base", "--is-ancestor", origin, older)
    return True


def export_chain(repository, tip, output):
    if not repo._hex(tip,40):
        raise ValueError("Exact Git tip required")
    output = Path(output)
    output.mkdir(parents=True,exist_ok=True)
    commits = repo._git(repository, "rev-list", "--first-parent",
                        "--max-count=40", tip).decode().splitlines()
    if not commits or commits[0] != tip:
        raise ValueError("Git tip ancestry unavailable")
    selected = []
    previous_commit = previous_generation = previous_digest = origin = None
    reused = reads = 0
    for commit in commits:
        # A results-only commit with exactly identical storage needs no
        # additional decompression or checksum computation. Only packed
        # storage is eligible; legacy history retains its original checks.
        if origin is not None and same_packed_storage(repository, previous_commit, commit, origin):
            reused += 1
            continue
        tree = repo._git(repository, "ls-tree", "--full-tree", commit,
                         "--", repo.MANIFEST, repo.SNAPSHOT, "paper-ledger.json")
        if not tree:
            break
        state, mode = repo.read_git_state(repository,commit)
        reads += 1
        generation, digest = state["generation"],state["sha256"]
        if previous_generation is not None:
            if generation == previous_generation:
                if digest != previous_digest:
                    raise ValueError("AUDIT_SAME_GENERATION_LEDGER_REWRITTEN")
                # A changed tree had to pass its own full bounded verification.
                # Do not replace the last selected snapshot or its origin.
                del state
                continue
            if generation != previous_generation-1:
                raise ValueError("AUDIT_SKIPPED_OR_REVERSED_LEDGER_GENERATION")
        file = output / (commit+".json")
        file.write_bytes(ledger.canonical(state))
        selected.append((commit,file))
        previous_commit,previous_generation,previous_digest=commit,generation,digest
        origin = None
        if mode == "segmented":
            manifest=json.loads(repo._git(repository,"show",commit+":"+repo.MANIFEST))
            origin=manifest["checkpoint"]["git_commit"]
        del state
        if len(selected) >= MAX_TRANSITIONS+1:
            break
    if len(selected)<2:
        raise ValueError("AUDIT_PREVIOUS_LEDGER_GENERATION_MISSING")
    # The existing chain verifier still requires all 16 transitions or genesis.
    (output/"manifest.tsv").write_text("".join(f"{sha}\t{file}\n" for sha,file in selected))
    print("PAPER_FORWARD_EXPORT",json.dumps({"distinct_snapshots":len(selected),
          "independent_reads":reads,"identical_packed_commits_reused":reused,
          "tip":tip},sort_keys=True),flush=True)
    return selected


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--repository",required=True)
    parser.add_argument("--tip",required=True)
    parser.add_argument("--output",required=True)
    args=parser.parse_args()
    export_chain(args.repository,args.tip,args.output)
