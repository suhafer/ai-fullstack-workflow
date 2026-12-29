# Card self-test flow

One card goes from expected results to a verified report. The developer approves the plan and asks for the result to be posted. The skills do the rest.

```mermaid
flowchart TD
  subgraph dev["Developer"]
    approve["Approve<br>scenarios and AC map"]
    post["Ask to post<br>/e2e-post, on request"]
  end
  subgraph skills["Skills"]
    draft["Draft<br>/e2e-generate"]
    review["Review by developer"]
    write["Write tests<br>Gherkin + steps"]
    check["Check"]
    pre["Preflight<br>deploy check, session"]
    deployed["Deployed"]
    run["Run<br>/e2e-run"]
    done["Done"]
    report["Report<br>PASS or not"]
    pass["PASS"]
    after["After PASS<br>promote, smoke"]
  end
  draft --> review --> approve --> write
  write --> check --> pre --> deployed --> run --> done --> report --> pass --> after
  report -.-> post
  pre -->|change missing| stop["Stop: not deployed"]
  run -->|test fault| repair["Repair<br>max 2 attempts, tests only"]
  repair -->|rerun| run
```

- **Draft:** `/e2e-generate` writes scenarios from the expected results on the ClickUp card.
- **Approve:** the developer checks the scenarios and how they map to the acceptance criteria (AC).
- **Preflight:** if the change is not deployed, the flow stops.
- **Repair:** only for faults in the test itself. At most 2 attempts, and app code is never touched.
- **Post:** `/e2e-post` sends the result to the card only when asked.
