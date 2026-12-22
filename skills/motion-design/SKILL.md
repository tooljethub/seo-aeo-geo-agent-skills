---
name: motion-design
description: Add/review UI animation. Inspired by Emil Kowalski (MIT), original text.
---
# Motion Design

Gate: animate only if it explains state, guides eye, or confirms action. Entrance ease-out, on-screen ease-in-out, hover ease, constant linear; never ease-in entrance, never scale(0) start ~0.95+fade. UI <300ms, press 100-160, dropdown 150-250. transform/opacity only. Reduced-motion + hover gating ship together. ToolJet: no motion harming calculator speed/CLS; verify desktop+mobile.
Library choice + licence boundaries: see [docs/animation-ui-library-decision-2026-12-22.md](../../docs/animation-ui-library-decision-2026-12-22.md) (anime.js vanilla vs Motion React vs CSS-only; Kokonut Pro / Bklit Studio never copy; Manus benchmark only).
