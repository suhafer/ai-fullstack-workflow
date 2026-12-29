# AI-assisted full stack workflow

How I plan, build and verify features across 20 repos of a hotel management platform (PMS), with AI context that stays synced to the real code.

## My path

I started as a mobile developer, moved into QA, and became full stack after joining my current company. AI made that switch possible. I built a system that keeps the AI's context synced to the real code across 20 repos. I turned my QA background into an E2E pipeline, so I own features from plan to verified release.

## The problem

- A feature can cross 20 repos: 4 frontends, 14 backend services, a Hasura database repo and an E2E repo.
- Hand-written context goes stale as the branches move.
- With stale context, the AI guesses.

## The system

Each repo family has its own knowledge files. A scan compares `master` and `staging` with a recorded baseline commit, and update skills write down what changed after reading the real diffs. A cross-repo graph records who depends on whom. The tooling only reads the source repos.

```mermaid
flowchart LR
  repos["20 repos<br>master + staging"] -->|git fetch| scan["scan.py<br>diff since baseline"]
  skills["Update skills"] -->|run| scan
  scan -->|--save| state[("Sync state")]
  scan -->|changed diffs| files[("Knowledge files")]
  rel[("relations.json")] -->|graph| ctx["ctx.py<br>read-only lookup"]
  files --> ctx
  files --> plan["Plan a card"]
  files --> review["Review PRs"]
  files --> e2e["E2E self-test"]
```

Details: [knowledge baseline](docs/01-knowledge-baseline.md)

## Plan → build → verify

The card's expected results become E2E scenarios. I approve them before tests are written, and tests run only against code that is deployed.

```mermaid
flowchart TD
  draft["Draft scenarios<br>/e2e-generate"] --> review{"Developer<br>approves"}
  review --> write["Write tests<br>Gherkin + steps"]
  write --> check["Check"] --> pre{"Preflight<br>deploy check, session"}
  pre -->|change missing| stop["Stop: not deployed"]
  pre -->|deployed| run["Run<br>/e2e-run"]
  run -->|test fault| repair["Repair<br>max 2, tests only"]
  repair -->|rerun| run
  run --> report["Report"]
  report -->|PASS| after["Promote, smoke"]
```

Details: [card self-test flow](docs/02-card-self-test-flow.md) and [E2E setup](docs/03-e2e-setup.md)

## Guardrails

- Planning is read-only. The AI never edits code while planning.
- Test repair is capped at 2 attempts and changes only tests, never app code.
- A test is never weakened to get a pass.
- Preflight checks the deployed CircleCI revision before any run.
- Production is read-only by default. Writes go only to a test property.

More: [guardrails and lessons](docs/04-guardrails-and-lessons.md)

## What I'd improve next

- Bring the remaining knowledge files into auto-sync: 80 of about 115 are covered.
- Start the refresh automatically, so it doesn't depend on me remembering to run it.
- Add a check that claims in the knowledge files still match the code.

## Docs and examples

- [01 Knowledge baseline](docs/01-knowledge-baseline.md)
- [02 Card self-test flow](docs/02-card-self-test-flow.md)
- [03 E2E setup](docs/03-e2e-setup.md)
- [04 Guardrails and lessons](docs/04-guardrails-and-lessons.md)
- [Sample rules file](examples/RULES.example.md)
- [Shared update procedure](examples/PROCEDURE.example.md)
- [Scan sketch](examples/scan.example.py)

---

*Sanitized writeup; names are generic and no company code is included.*
