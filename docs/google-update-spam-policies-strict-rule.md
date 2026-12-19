# Google Update Watch — Spam Policies Strict Rule (mandatory, every audit)

Owner order 2026-12-19: watch every Google Search update, check the website for
the mistakes each update targets, fix any found, and update repository +
website. This rule runs in **every daily audit** and every website check.

## What happened — December 2026 spam update
- Google's December 2026 spam update ran 8–9 Dec 2026 (Search Status
  Dashboard), global, all languages. Google named no specific tactic; spam
  updates improve automated detection (SpamBrain) of existing spam policies —
  they are not new rules and not a core update.
- A December 2026 core update was pre-announced 24 Nov 2026 (longer, more
  complex questions; personalised results) and had not started when last
  checked 2026-12-19. Watch the dashboard; do not confuse the two.
- 2026 spam updates so far: 24 Mar, 24 Jun, 18 Aug, 24 Sep, 8 Dec.
  Nov 2026 core update: 10–24 Nov. Spam policy docs were clarified
  15 May 2026 to cover manipulating generative AI responses in Search.
- Sources: Google Search Central spam policies
  (developers.google.com/search/docs/essentials/spam-policies), Google Search
  Status Dashboard. Re-check both every audit; never rely on a reel/post alone.

## The four named practices — check + fix
1. **Scaled content abuse** — many pages made mainly to rank, not to help,
   however created (bulk AI pages without added value, scraped/stitched
   content, keyword-stuffed nonsense). Our guard: every tool page must have a
   working calculator, pre-filled worked example, unique human-written manual
   and 8 FAQs; no bulk thin pages, no city/country-swapped duplicates, no
   programmatic pages without unique value per page. Audit: duplicate
   titles/names/URLs = 0, thin pages flagged, cannibalisation pairs reviewed
   with GSC data before any merge/swap; never touch a performing page.
2. **Link spam** — links made mainly to manipulate rankings (paid links,
   packages, swaps, exact-match anchor stuffing, widget/footer link schemes).
   Our guard: free legitimate backlinks only (directories, profiles, resource
   pages, broken-link replacement, unlinked mentions, genuine guest
   contributions), founder disclosure in Q&A, helpful far more often than
   linking, attribution links in embeds kept honest and relevant. Audit:
   outbound external links reviewed for paid/irrelevant schemes; never buy
   links; any paid deal is the owner's decision.
3. **Doorway abuse** — pages/sites built to rank for similar queries that
   funnel users to a less useful destination (city pages with name swapped,
   near-identical pages closer to search results than a browseable hierarchy).
   Our guard: one primary keyword = one page, one canonical URL per tool,
   12 real category hubs, no region/city variants, no funnel pages. Audit:
   slug scan for city/country variants = 0, duplicate-intent pairs flagged.
4. **Expired domain abuse** — buying an expired domain and repurposing it to
   rank low-value content on its old reputation. Our guard: tooljethub.com is
   the owner's own original domain, content is original tools; never buy
   expired domains for ranking, never move content to dodge a policy action.

## Also check every audit (full spam-policy list)
Cloaking, hacked content, hidden text/links, keyword stuffing,
machine-generated traffic, malicious practices/back-button hijacking,
misleading functionality, scraping, site reputation abuse (third-party
content borrowing host ranking signals), sneaky redirects, thin affiliation,
user-generated spam (moderate comments/reviews). Plus: GSC Manual actions +
Security issues reports, index coverage, and traffic movement around update
dates (attribute a drop only if it starts inside the rollout window; wait
5–7 days of settled data before major changes).

## Daily audit procedure
1. Check Google Search Status Dashboard + Search Central documentation
   changelog for new/running updates; record name, dates, type
   (core/spam/Discover), and what Google actually said vs speculation.
2. Run the four-practice check above on live pages (registry, sitemap,
   sample/all tool pages, outbound links, duplicate/thin scan).
3. Fix safe issues immediately: backup first, one writer, purge, live verify.
   Anything destructive (merge/delete/301/swap) needs GSC/Semrush evidence +
   owner approval.
4. Update this doc + AI-RULES when Google changes a policy; push to the
   repositories and verify on GitHub. Local-only is not done.
5. Report exact counts: update checked, pages scanned, issues found/fixed/
   owed, unverified items named plainly. Never guarantee ranking/traffic.
