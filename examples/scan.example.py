#!/usr/bin/env python3
"""ILLUSTRATIVE SKETCH: not the real tool.

Shows the idea: compare each branch with a recorded baseline SHA,
list what is new, and record a new baseline only with --save.
"""
import argparse
import json
import subprocess
from pathlib import Path

REPOS = {"web-app": "repos/web-app", "billing-service": "repos/billing-service"}
BRANCHES = ["master", "staging"]
STATE = Path("sync-state.json")  # written only with --save


def git(path, *args, check=True):
    return subprocess.run(["git", "-C", path, *args], capture_output=True, text=True, check=check)


def is_ancestor(path, old, ref):
    return git(path, "merge-base", "--is-ancestor", old, ref, check=False).returncode == 0


def scan(path, baseline):
    git(path, "fetch", "origin", *BRANCHES)
    heads = {}
    for branch in BRANCHES:
        ref = f"origin/{branch}"
        heads[branch] = git(path, "rev-parse", ref).stdout.strip()
        old = baseline.get(branch)
        if not old:
            print(f"  {branch}: no baseline yet")
        elif not is_ancestor(path, old, ref):
            # A range from an abandoned path would show old commits as new.
            print(f"  {branch}: baseline is not an ancestor; filter by date instead")
        else:
            span = f"{old}..{ref}"
            print(f"  {branch}: new commits")
            print(git(path, "log", "--first-parent", "--oneline", span).stdout)
            print(git(path, "diff", "--stat", span).stdout)
    return heads


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--save", action="store_true", help="record the new baseline")
    args = parser.parse_args()
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    for name, path in REPOS.items():
        print(name)
        heads = scan(path, state.get(name, {}))
        if args.save:
            state[name] = heads
    if args.save:
        STATE.write_text(json.dumps(state, indent=2))


if __name__ == "__main__":
    main()
