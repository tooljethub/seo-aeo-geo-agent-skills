# Research Tricks & Tips — SEO, AEO, GEO, Article, Design, Backlinks

Paraphrased synthesis, researched 2026-12-16. Credit and sources at the end.
No ranking guarantee. Legitimate methods only.

## 1. The one principle behind every trick
Search and AI answers reward the same thing: a page that is crawlable,
indexed, and genuinely the best, most original answer to one clear intent.
Google's own generative-AI guidance says foundational SEO still applies to
AI Overviews / AI Mode, and unique, non-commodity, people-first content
matters more in the long run than any special AI file or markup trick.
So: fix foundations first, then add answer/citation layers — never reverse.

## 2. SEO tricks that actually help
- One primary keyword = one page; map every URL to one intent, kill
  cannibalisation by merging or re-angling duplicates (301, never delete).
- Title ≤60 chars with the keyword early; meta ≤160 with a reason to click.
- Descriptive, stable URLs; one canonical per page; sitemap submitted in
  Search Console + Bing; robots allows search/AI crawlers you want.
- Internal links: hub-and-spoke. Every page links to its hub and 3–6 truly
  related siblings with natural anchors; no orphan pages; no link paragraphs
  stuffed with unrelated anchors.
- Speed: cache, minify, defer non-critical JS, lazy images, WebP; measure
  with PageSpeed, target LCP <2.5s, CLS <0.1, INP <200ms.
- Schema that matches visible content only: WebApplication/Article,
  FAQPage (visible FAQs), BreadcrumbList, Organization sameAs. Never fake
  AggregateRating.
- Freshness: update rates/dates/facts, show "last updated", re-request
  indexing only for meaningful changes.

## 3. AEO (answer engines) tricks
- Answer first: a 40–60 word direct answer right under the H1, then depth.
- One idea per heading; headings phrased as the questions people ask
  (People Also Ask / query fan-out sub-questions become H2/H3 + FAQ).
- Short paragraphs (2–3 lines), lists and tables for extractable facts.
- Definition, formula, worked example, benchmark, common mistakes — the
  chunks answer engines lift verbatim.

## 4. GEO (generative engines) tricks — evidence based
The KDD 2024 GEO paper (Aggarwal et al., Princeton/IIT Delhi/Georgia Tech/
Allen Institute; 10,000-query GEO-bench) found, paraphrased:
- Adding attributed quotations, statistics, and cited sources raised a
  page's share of the AI answer the most (roughly 30–40% relative in the
  lab test); fluency/easy-to-understand edits also helped.
- Keyword stuffing lowered visibility — never stuff.
- Lower-ranked sources gained the most from citations/statistics, so a
  small site can win citations before it wins classic rankings.
Practical translation: replace vague claims with a number + source + date;
quote a named expert/founder; cite primary sources inline; keep sentences
fluent and simple; state entities clearly (who/what/where) for extraction.
Caveat: lab/Perplexity test, not a promise on the live web.

## 5. Article structure that ranks and gets cited
1. H1 = main keyword + clear promise. 2. 40–60 word direct answer.
3. Table of contents for long pieces. 4. H2 per sub-intent (keyword family:
synonyms/entities in headings, not repeated exact keyword).
5. Worked example with real numbers that agree everywhere on the page.
6. Comparison table / benchmarks. 7. Common mistakes. 8. FAQ (real
questions). 9. Author, sources, last-updated, disclaimer where YMYL.
10. 3–6 internal links + one clear next step (tool/product).
Write like a human expert: first-hand detail, specific numbers, no filler,
no robotic repetition. Product pages: keyword title, benefit bullets,
specs table, honest pros/cons, FAQ.

## 6. Website structure & design tips
- Shallow architecture: Home → 12 hubs → pages (≤3 clicks anywhere).
- One consistent design system: light, readable, aligned boxes, no extra
  spacing/buttons, nothing off-screen on mobile (test 412px + desktop).
- Trust surface: About with real author, Contact, Privacy/Terms/Disclaimer,
  cookie consent, consistent logo/brand everywhere, social sameAs.
- Agent-ready layer: llms.txt, tools registry JSON, Markdown on
  `Accept: text/markdown`, WebMCP tool registration, MCP server card,
  robots Content-Signal — small, honest, kept in sync with real content.
- Score every surface /100 (technical, on-page, AEO, GEO, schema, links,
  speed, agent-ready, legal, social) and re-scan after fixes.

## 7. Backlinks — legitimate only
Earn, never buy. What works: original data/studies journalists cite;
expert commentary for reporter requests; linkable assets (free tools,
calculators, templates, checklists, embeddable widgets with a natural
credit link); genuine guest articles written for the host's readers;
broken-link and resource-page outreach that helps the owner; reclaiming
unlinked brand mentions; relevant directories/profiles (Product Hunt,
AlternativeTo, SaaSHub) with honest descriptions.
Banned by Google link-spam policy and by this repo: paid links, PBNs,
mass auto-accounts, comment spam, keyword-rich anchor campaigns, excessive
exchanges, hidden widget/footer links. Pitch short and personal, follow
up once, measure referring domains + referral traffic + AI citations.

## 8. YouTube / video research notes (paraphrased)
Creator-education channels (incl. the Ghulam Ali SEO channel synthesis in
docs-seed) converge on: semantic/topic coverage over exact-match density,
keyword-family clustering (one main + family terms in H2/H3/FAQ), answer
chunks up front, entity + schema trust, and measuring AI share-of-voice
with a fixed prompt set. Treat video claims as hypotheses: verify against
Google docs, Search Console and your own data before applying.

## Sources (credit)
- Google Search Central, generative AI features guide:
  https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- GEO paper summaries: https://www.aisyndicate.com/blog/what-the-geo-study-found/
  and https://beket.ai/blog/what-research-says-getting-cited-by-ai-engines-guide-2026/
- White-hat link building: https://technseo.com/blog/link-building-strategies-2026
  and https://thelinkee.com/blog/white-hat-link-building/
- Ghulam Ali SEO channel synthesis: docs-seed/docs/ghulam-ali-channel-synthesis.md
