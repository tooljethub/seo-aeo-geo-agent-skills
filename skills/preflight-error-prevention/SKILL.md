# preflight-error-prevention

Catch errors before they happen: every agent task runs preflight checks first, so work does not die mid-run.

## Preflight checklist (all must pass or be reported)
1. **Target verified live** — URL/repo/page fetched fresh; never trust memory or a stale snapshot.
2. **Access confirmed** — signed in to the right account/channel/site; wrong-account check named explicitly.
3. **Backup exists** — dated backup taken and readable before any write.
4. **One writer** — no parallel writer on the same shared file; lock or queue.
5. **Inputs complete** — every value the task needs is present verbatim; missing input = stop and ask, never guess.
6. **Limits checked** — daily/platform quotas and rate limits checked before starting a batch; chunk size fits the remaining quota.
7. **Dry run** — smallest chunk first (RED-first test where code is involved); proceed only on green.
8. **Rollback ready** — exact undo step written down before the write.
9. **Secret scan** — files to be pushed/sent scanned; hits block the push.
10. **Stop rules armed** — 429, auth failure, unexpected diff, or verification mismatch = stop, report where it stopped, never retry blindly.

## During work
- Smallest verified chunk, report after each chunk, never end silently.
- On failure: state what stopped, what already took effect, and the next smallest step. Never invent a cause.
- Re-verify live after every write (size/hash/HTTP/markers), not from the tool's own success message.

## Guardrails
- Verify live before claiming done.
- Backup before writes; one writer on shared files.
- Never invent numbers, volumes, rankings or reviews.
- No spam, bought links, mass accounts, or secret exposure.
