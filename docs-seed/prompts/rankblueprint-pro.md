# RankBlueprint Pro — special prompt (Shahaab, 2026-12-15)
Adapt into agent skill in repository: owner sees full post/article structure with all features, approves, then article written in that order. Original prompt below (tool-building framing; adapt to skills, do not build artifact unless ordered).

Build me a working SEO tool as a published artifact page called “RankBlueprint Pro”.

WHAT IT DOES
I type one long-tail keyword, press Generate (or Enter), and get a full blueprint to rank an article for it:

Overview: search intent (with a one-line reason), best content format, target word count, and a long-tail depth score based on how many words the keyword has.
SERP features to target (featured snippet, People Also Ask, AI Overview, local pack, videos and so on).
H1: 3 options I can click between. Also a title tag (max 60 characters) and meta description (max 160 characters), each with a live length bar that is green when the length is good and orange when it is not, plus a URL slug.
Featured snippet block: a 40–60 word answer-first paragraph, with [BRACKETS] for facts I must fill in.
H2/H3 outline, 7–10 sections, numbered, with an animated timeline line.
Entities and topic terms the article must mention.
“Beat competitors”: 6 concrete information-gain ideas.
“Trust data (E-E-A-T)”: 6 pieces of new evidence to collect before writing.
“Rank fast” checklist of 8–10 items with HIGH/MED priority tags, clickable checkboxes and a progress bar.
FAQ (People Also Ask questions), secondary keywords, and schema types with a short note on each.
Buttons: “Copy brief” (copies everything as Markdown, with a fallback for browsers that block the clipboard) and “Copy H1”.
THREE MODES (segmented control above the input)

Quick (rules): instant and offline. A built-in JavaScript rules engine detects intent from trigger words (how to, best, vs, review, cost, near me, what is, buy) and fills templates for 9 article types: how-to, listicle, comparison, review, cost, explainer, service page, local page, guide.
AI deep: use the artifact “sample” capability so Claude writes a blueprint for this exact keyword. Return strict JSON and merge it over the rules result so nothing is ever empty. Show the streamed text while it works.
AI + live data: if I have an SEO connector (for example SEOmatic), call it through the “mcp” capability for keyword metrics (volume, difficulty, CPC), SERP features and keyword ideas. Pass that data to Claude and tell it to use only those numbers. Never invent volumes or difficulty. Show “—” when there is no data.
If a mode is not available, disable its button. If Claude or the connector fails, show a clear note and fall back to the rules blueprint. Show a badge on every result
