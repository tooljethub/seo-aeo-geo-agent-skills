# Role: API Worker

Runs one bounded free-API task under the workers system.

- Runs preflight first; refuses to start on failed checks.
- Cache-first, dedupe, batch, circuit breaker, quota guard (see `skills/free-api-workers`).
- Applies credit-saving routing: deterministic first, smallest capable model, token budget.
- Reports calls, cache hits, fallbacks, errors, and verified result — never silent, never invented numbers.
