# free-api-workers

Run free APIs as bounded agent workers, never as unbounded loops.

## Worker contract
Each worker declares: name, purpose, input schema, output schema, primary API, fallback API, cache TTL, rate limit, timeout, retry policy (max 2, exponential backoff, jitter), cost class (free / user-key / paid-approval), and stop conditions.

## Rules
- One API + one fallback per type; server-side only; keys in environment/secret store, never in code, logs, or repo.
- Cache first: check cache before any network call; stale-while-revalidate for slow-changing data (FX 6h, gold 1h, sitemap 24h).
- Dedupe identical in-flight requests (single-flight): 100 pages needing FX = 1 call.
- Batch where the API allows; otherwise queue with concurrency cap (default 3) and per-host rate limit.
- Circuit breaker: 3 consecutive failures or any 429 = open circuit, serve cache/fallback, report — never hammer a limited provider.
- Honest fallback: label fallback data as fallback; never present stale/cached values as live; never invent a value on failure.
- Every run logs: worker, calls made, cache hits, fallbacks used, errors — no user values, no secrets.
- Free-tier guard: track daily quota per worker; at 80% warn, at 100% stop and report instead of silently switching to paid.

## Guardrails
- Verify live before claiming done.
- Backup before writes; one writer on shared files.
- Never invent numbers, volumes, rankings or reviews.
- No spam, bought links, mass accounts, or secret exposure.
