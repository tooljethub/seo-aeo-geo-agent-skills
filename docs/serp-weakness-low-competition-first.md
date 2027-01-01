# SERP Weakness Score + Low-Competition-First Sequencing

Original method note, added 2027-01-02 after reviewing public SEO teaching
material (Ghulam Ali, "7 Lessons From My Biggest Mistakes", Facebook reel
1000190646082143) against this repository. Ideas are paraphrased and adapted
to this project's locked rules; no transcript or wording is copied. No ranking
guarantee.

## Why this exists

Keyword difficulty scores alone mislead. A term can show high volume and
still be unwinnable for a young site, while a small term with a weak results
page can rank and compound. Judge the actual results page before committing.

## The four SERP-weakness signals

Score each candidate query 0–4 by inspecting the live top 10:

1. **A low-authority site already ranks in the top 5.** If a small site can
   hold a top position, the query is contestable.
2. **Some ranking pages do not match the intent.** Forums, homepages, or
   off-topic pages in the top 10 mean Google lacks a good answer.
3. **Ranking pages are old or thin.** Stale dates, short content, missing
   worked examples, or broken elements signal a beatable incumbent.
4. **Few pages target the exact phrase in their title** (low allintitle-style
   count). Low exact-match competition means a focused page stands out.

Decision rule:
- Score 3–4: build now, even at modest volume (a winnable 50-search query
  beats an unwinnable 7,000-search query for a young site).
- Score 2: build only if it completes a topic cluster.
- Score 0–1: park it; revisit after authority grows.

Always record volume/KD with source and date next to the score. Never invent
either number.

## Low competition first, high volume later

Sequence a young site's roadmap by winnability, not volume:

1. Tier 1 — weak-SERP long-tails inside one topic cluster (score 3–4).
2. Tier 2 — cluster hub page once supporting pages index.
3. Tier 3 — higher-volume head terms only after the cluster earns
   impressions and links.

Topics rank, not isolated keywords: map the cluster first (hub + spokes,
one intent per URL), then assign each query exactly one home page. Same-intent
variants merge into one page; different intent gets its own URL.

## Technical gate before content scale

Do not scale pages on a broken foundation. Before a content batch, verify:
crawlability and indexation state, mobile rendering, Core Web Vitals basics,
canonical/sitemap correctness, and no accidental noindex. Technical debt
compounds; fixing it after hundreds of pages costs far more.

## Backlink quality gate

Prefer few relevant links over many weak ones. A link worth pursuing is:
relevant to the topic, on a real page with real audience, editorially placed,
from a site that itself ranks, and pointing to the exact page that answers
the query. Build foundational profiles/citations first, then earn topical
mentions (Q&A, guest content, podcast/community appearances). No bought,
spam, or mass-account links.

## Patience with checkpoints

SEO payoff is slow and uneven. Plan in phases and judge by leading
indicators, not daily rank checks:

- Month 1: foundation, indexation, first impressions.
- Months 2–3: long-tail positions, CTR learning from Search Console.
- Months 4–6: cluster authority, head-term movement, link earning.

Google Search Console is the primary free feedback loop: impressions,
position bands, CTR by query, index coverage, and the long-tail filters.
Review weekly; change one variable at a time; record what changed and when.

## Audit checklist addition

For every new page or tool, the audit must now record:
- SERP-weakness score (0–4) with the four signals noted
- Cluster home (hub/spoke) and cannibalization check
- Technical gate pass/fail before publish
- Link plan: foundational done, topical targets named
- GSC baseline (impressions/position) and review date
