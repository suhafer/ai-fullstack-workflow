# Guardrails and lessons

## Guardrails

- Planning is read-only. The AI never edits code while planning.
- Test repair is capped at 2 attempts and may only change tests, never app code.
- Never weaken a test to get a pass.
- Preflight checks the deployed CircleCI revision before running, so tests never run against code that isn't deployed.
- Production is read-only by default. Writes go only to a test property.

## Lesson: check ancestry before trusting a baseline

`master` and `staging` are re-merged often. A stale baseline can sit on an abandoned path and make about 190 old commits look new.

Always check first:

```sh
git merge-base --is-ancestor <old> origin/staging
```

If it fails, filter by date and cross-check against what is already documented.

## Lesson: rules come from real bugs

Each rule carries a date. Examples:

- Retry only queries, never mutations, without an idempotency key. This avoids posting a charge twice.
- Refunds are stored as negative numbers, so add them; don't subtract.
- Memoize hook return wrappers to avoid hidden infinite effect loops.
