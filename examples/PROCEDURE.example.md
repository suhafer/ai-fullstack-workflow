# Update procedure (shared by the update skills)

Used by `/update-knowledge`, `/update-frontend` and `/update-service`.

## Hard rules

1. Source repos are read-only. Fetching is allowed.
2. Back up every knowledge file before editing it.
3. Never run builds.
4. Read the real diffs. A title is not evidence.

## Steps

1. **Scan.** Run `scan.py`. It fetches `master` and `staging` and lists what changed since the baseline.
2. **Check ancestry.** `git merge-base --is-ancestor <old> origin/staging`. If it fails, filter by date and cross-check against what is already documented.
3. **Read.** Open the code diff for each change you will document.
4. **Write.** Append a dated section: what is on `master`, what is staging-only, and hazards.
5. **Graph.** Add an edge to `relations.json` only after reading the code behind it.
6. **Save.** Run `scan.py --save` to record the new baseline.
7. **Report.** Per repo: what changed, hazards, and what was not verified.
