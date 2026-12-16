# Free-API Agent / Workers System

How this toolkit runs free APIs and AI as safe, cheap, self-checking workers.

## Layers
1. **Preflight** (`skills/preflight-error-prevention`) — target, access, backup, one-writer, inputs, limits, dry run, rollback, secret scan, stop rules. Nothing runs until preflight passes.
2. **Workers** (`skills/free-api-workers`) — each free API is a bounded worker: schema in/out, primary + fallback, cache TTL, rate limit, timeout, max-2 retries, circuit breaker on 429/failures, quota guard at 80%/100%.
3. **Credit saving** (`skills/credit-saving`) — cache, dedupe, batch, small-model routing, token budget, deterministic-first, stop rules, artefact reuse, measured reporting.
4. **Verification** — live re-check after every write; fresh-context review APPROVE/WARNING/BLOCK; honest fallback labelling.
5. **Reporting** — per-chunk verified report: done, remaining, calls made, cache hits, fallbacks, errors, next smallest step. Never end silently.

## Default worker settings
| Setting | Default |
|---|---|
| Concurrency | 3 per host |
| Timeout | 15s |
| Retries | max 2, backoff + jitter |
| Circuit breaker | 3 failures or any 429 |
| Cache | FX 6h, gold 1h, sitemap/llms 24h, audit page 1h |
| Quota guard | warn 80%, stop 100% |
| Token budget | set per task before start |

## Failure behaviour
Stop, keep what already took effect verified, report exactly where it stopped and the next smallest step. Never invent a cause, a value, or a saving.
