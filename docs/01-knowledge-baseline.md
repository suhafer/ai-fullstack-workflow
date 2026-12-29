# Knowledge baseline (context sync)

## Scope

20 repos: 4 frontends, 14 backend services, 1 database repo (Hasura) and 1 E2E repo. The source repos are read-only to the tooling.

## Knowledge files

Each repo family has up to 5 files. There are about 115 in total, and 80 belong to auto-synced families.

| File | Holds |
|---|---|
| MASTER | Architecture, cross-repo dependencies, staging-only and hazard sections |
| RULES | Short daily rules |
| ONBOARDING | How to get started in the repo |
| CHECKLIST | What to verify before hand-off |
| PR_REVIEW | What to check in a review |

## Sync

```mermaid
flowchart LR
  repos["20 repos<br>master + staging"] -->|git fetch| scan["scan.py<br>diff since baseline"]
  skills["/update-knowledge<br>/update-frontend<br>/update-service"] -->|run| scan
  scan -->|--save| state[("Sync state<br>SHA per repo")]
  scan -->|changed diffs| files[("Knowledge files")]
```

- `scan.py` fetches `origin` for `master` and `staging`, compares each repo with its baseline SHA, and lists new PRs and changed files.
- `--save` records the new baseline. Nothing else writes the sync state file.
- The update skills share one [procedure](../examples/PROCEDURE.example.md): back up first, read the real diffs, never run builds. They append dated sections.

## Cross-repo graph

`relations.json` holds 87 edges, 7 release-order rules and 11 themes. An edge is added only after the code has been read, never inferred.

`ctx.py` is a read-only lookup over the knowledge files and the graph: `--file`, `--find`, `--impacts`, `--mermaid`.

## Who reads it

```mermaid
flowchart LR
  rel[("relations.json")] -->|graph| ctx["ctx.py"]
  files[("Knowledge files")] --> ctx
  files --> plan["/read-knowledge<br>plan a card"]
  files --> review["/review-pr"]
  files --> e2e["E2E skills"]
```

| Use | What it does |
|---|---|
| `/read-knowledge "plan a card"` | Loads MASTER sections by search, checks the code on both branches, writes a plan, edits nothing |
| `/review-pr` (and a list variant) | Reads PR_REVIEW, CHECKLIST, RULES, then MASTER; writes a report to `pr-reviews-reports/`; warns when the knowledge is behind |
| `/e2e-generate` | Reads MASTER, RULES and CHECKLIST |
| `/e2e-smoke-prod` | Reads the staging-only and hazard sections |
| `/e2e-refresh` | Updates the features that a sync lists as stale |
