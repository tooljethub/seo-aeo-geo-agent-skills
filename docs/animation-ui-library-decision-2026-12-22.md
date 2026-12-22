# Animation and UI Library Decision (2026-12-22)

Decision record for the motion-design and design-taste skills. Written in
our own words from upstream documentation and licences; nothing is vendored
or copied from any of these projects. Re-verify licences before adoption —
free and paid tiers sit side by side in several of them.

## The decision

| Surface | Use | Why |
|---|---|---|
| WordPress / plain HTML pages | CSS first; [anime.js](https://github.com/juliangarnier/anime) (MIT) only when CSS cannot express the motion | Vanilla JS, no build step, works without React |
| A future React app/dashboard | [Motion](https://github.com/motiondivision/motion) core (MIT) | React-native animation model; Motion+ is a paid add-on, not required |
| AI-chat UI patterns | Study [KokonutUI](https://github.com/kokonut-labs/kokonutui) free registry (MIT) as reference | Strong prompt-input/approval/citation patterns; **Kokonut Pro is paid and not MIT — never copy Pro** |
| Chart/dashboard patterns | Study [Bklit UI](https://github.com/bklit/bklit-ui) chart components (MIT) as reference | Animated chart patterns; **Bklit Studio is proprietary — do not copy Studio** |
| Agent workflow benchmark | Manus.ai as a competitor reference only | Paid autonomous-agent SaaS; not installable, no free API to embed |

**One animation engine per surface, never both.** anime.js and Motion
overlap; loading both for the same job wastes bytes and creates conflicting
timing models. ToolJet Hub's website is WordPress + plain JS today, so
KokonutUI/Bklit/Motion-React cannot be installed there — they are pattern
references for a future React surface, and no page or profile may claim
them as part of the stack until they are actually used.

Motion also publishes its own MCP/skill material upstream; reference it,
do not vendor it into this repository.

## Guardrails (apply to every option above)

1. Animate only if it explains state, guides the eye, or confirms an
   action. UI motion stays under ~300ms.
2. `transform` and `opacity` only. Reserve space for animated content so
   layout never shifts — animation must not cost CLS or LCP.
3. Respect `prefers-reduced-motion`: provide a no-motion path that still
   communicates the same state change.
4. Pin exact library versions; never load an unpinned "latest" build.
5. Charts always ship with a data table or text summary next to them, so
   the information survives without animation (accessibility and AEO).
6. Licence boundary check before copying anything: free MIT registry
   code is reusable with attribution; Pro/Studio/Motion+ material is not.
7. Manus-style benchmark patterns (task decomposition, deliverable-first
   output, credit-cost awareness) may be described in our own words.
   Never give such a service accounts, secrets, or customer data, and
   never present its output as our own verified work.
