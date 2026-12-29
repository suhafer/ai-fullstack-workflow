# E2E setup

```mermaid
flowchart TD
  dev["Developer<br>approves and confirms"] -->|command| skills["Claude skills<br>/e2e-generate, run, post"]
  card["ClickUp card<br>expected results"] -->|read card| skills
  skills -->|write scenarios| repo["E2E repo<br>cards, features, steps, pages"]
  skills -->|start| runner["Runner<br>npm run e2e + preflight"]
  ci["CircleCI<br>deployed revisions"] -->|--ci sha| runner
  runner --> pw["Playwright<br>playwright-bdd + fixtures"]
  pw -->|drives UI| apps["Staging apps<br>app, portal, booking"]
  apps -->|GraphQL| db[("Staging Hasura<br>app data, test seeding")]
  pw -->|evidence| reports["reports/<br>results and evidence"]
```

| Part | Role |
|---|---|
| `cards/`, `features/`, `steps/`, `pages/` | Scenarios, Gherkin, step code and page objects |
| Runner | `npm run e2e`, with a preflight that takes the deployed revision from CircleCI |
| Playwright | `playwright-bdd` and fixtures, driving the staging UI |
| `reports/` | Results and evidence |

## Production smoke

Read-only by default and guarded. Writes go only to a test property.
