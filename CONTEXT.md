# Cartouche

A Claude Code skill that turns essay/article excerpts into bespoke-designed
Instagram carousels. Part of the AUTOMATON family (alongside Facsimile,
Apothecary, Mirage).

Design intent: substitute Canva. Avoid both Canva's templated look *and*
generic AI-image-generator aesthetics. Every carousel gets fresh design.

## Glossary

- **Carousel** — one Instagram post composed of N slides (max 10). The unit
  of one `/cartouche` invocation. Slides share a design system but vary in
  layout.
- **Slide** — a single image in a carousel. Either 1080×1080 (square) or
  1080×1350 (4:5 portrait). Renders at 2x via Playwright.
- **Design system** — the per-carousel decisions: palette, typography pair,
  grid, motifs. Generated fresh per run by the agent (using the
  `frontend-design` skill); kept consistent across all slides in the
  carousel.
- **Layout variant** — the per-slide composition: full-bleed quote,
  pull-quote, two-column, numbered list, title card, etc. Layouts vary
  across slides within one carousel for rhythm.
- **Source** — the article or essay supplying the sentences. User pastes /
  references it; the agent proposes 5–10 carousel-worthy sentences
  conversationally; user edits the list before render.
- **Carousel directory** — `./out/<YYYY-MM-DD>-<slug>/` in the user's CWD.
  Contains `content.yaml`, `design.yaml`, `slides.yaml`, `carousel.html`,
  `carousel.css`, and `images/01.png`...`NN.png`.

## Decisions (resolved during initial grilling)

| #  | Decision                                                       |
| -- | -------------------------------------------------------------- |
| 1  | Output: IG square (1080×1080) and IG portrait (1080×1350).     |
| 2  | Unit per invocation: one carousel.                             |
| 3  | Input flow: hybrid — agent proposes sentences, user edits.     |
| 4  | Design source: bespoke per carousel, agent-generated.          |
| 5  | Distribution: Claude Code skill (not standalone CLI).          |
| 6  | Within-carousel: shared system + per-slide layout variation.   |
| 7  | Iteration: parameterised YAMLs + HTML/CSS; edit-and-rerender.  |
| 8  | System source: pure invention each run via `frontend-design`.  |
| 9  | Cross-run variety: stateless. Convergence risk accepted.       |
| 10 | Render: Playwright headless Chromium, 2x scale, one HTML.      |
| 11 | Sentence proposal: conversational. Output to CWD `./out/`.     |

No ADRs yet — none of the above meet the
hard-to-reverse + surprising + real-trade-off bar. Add them lazily if a
future revisit makes one warranted (Q4 is the most likely candidate).
