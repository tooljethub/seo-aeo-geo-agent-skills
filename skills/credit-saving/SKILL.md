# credit-saving

Save the user's AI credits and API quota without lowering quality.

## Techniques (in order)
1. **Cache** — reuse prior results keyed by input hash; TTL by data type; cache hits cost zero credits.
2. **Dedupe** — identical sub-tasks across a batch run once; single-flight for concurrent duplicates.
3. **Batch** — combine small same-type items into one call where quality allows; never batch across different intents.
4. **Small-model routing** — classify/extract/format with the smallest capable model; reserve large models for reasoning, writing, and final review.
5. **Token budget** — per-task budget set before starting; trim context to the needed excerpts, summaries instead of full dumps, structured output instead of prose where possible.
6. **Deterministic first** — code/regex/lookup before AI; AI only for the part that needs judgement.
7. **Stop rules** — hard caps on retries (max 2), loops (max iterations named upfront), and spend; hitting a cap stops and reports, never silently continues.
8. **Reuse artefacts** — templates, checklists, and prior verified reports instead of regenerating.
9. **Measure** — log calls, cache hits, model used, and estimated tokens per task; report savings honestly, never invent figures.

## Quality floor
Savings never justify wrong numbers, skipped verification, or thinner content than the standard. If saving would hurt quality, spend and say why.

## Guardrails
- Verify live before claiming done.
- Backup before writes; one writer on shared files.
- Never invent numbers, volumes, rankings or reviews.
- No spam, bought links, mass accounts, or secret exposure.
