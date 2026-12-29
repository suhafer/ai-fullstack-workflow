# Rules (sample)

Short daily rules for a frontend repo. Replace `YYYY-MM-DD` with the date the rule was learned.

## Core Rules

- Lazy-load every route: `const Page = lazy(() => import('./pages/Page'))`.
- Wrap private routes in `AuthGuard`, and property-scoped routes in `PropertyGuard` too.
- Keep auth state in one store only.
- Check permissions through the permission provider, not inline role checks.
- Never log tokens or keys.
- Add every new env var to `.env.sample`.

## Dated Rules

- **YYYY-MM-DD:** Retry only queries. Never retry a mutation without an idempotency key, or a charge can be posted twice.
- **YYYY-MM-DD:** Refunds are stored as negative numbers. Add them; don't subtract.
- **YYYY-MM-DD:** Memoize the object a hook returns, to avoid hidden infinite effect loops.

## Validation Rule

Run the smallest validation that proves the change:

- Auth flows.
- One role with the permission and one without.
- Both locales.

## E2E Rule

- Expected results come from the card.
- Add `data-testid` to new controls.
- Never weaken a test to get a pass.
