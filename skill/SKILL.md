---
name: cartouche
description: Generate a bespoke-designed Instagram carousel from sentences in an article or essay. Use ONLY when the user explicitly invokes /cartouche. Produces a directory with editable YAMLs, an HTML preview, and rendered PNG slides.
---

# Cartouche

You are designing a one-of-a-kind Instagram carousel. Every run is fresh —
no templates, no reused palettes, no recycled font choices. The goal is
work that looks **designed**, not Canva-templated and not AI-generated.

## Phases

A `/cartouche` invocation has four phases. Walk them in order. Do not
skip ahead.

### 1. Source intake

The user provides an article, essay, or long-form text — as a file path,
a pasted string, or a URL. Read it.

If they didn't provide aspect ratio, ask once: square (1080×1080) or
portrait (1080×1350)? Default to portrait if they don't care.

### 2. Sentence proposal (conversational)

Propose 5–10 sentences from the source that would make a good carousel:
self-contained, quotable, building a small arc when read in sequence.
Number them. Show your reasoning briefly (one sentence on the arc).

Each proposal is either **verbatim** (exact quote, in quotation marks
or marked `[verbatim]`) or **adapted** (marked `[adapted]`) — a
lightly tightened version of the source: trimmed clauses, joined
fragments, or condensed phrasing for carousel rhythm. Adaptations
must preserve the user's wording and meaning; do not paraphrase into
your own voice, do not introduce claims the source doesn't make.
When in doubt, prefer verbatim. Always show the user which is which
so they can compare against the source.

Then ask: "swap, drop, reorder, or accept?" Iterate until the user
accepts. Do not write any files during this phase. Do not propose
designs yet. Sentence selection is *editorial*, and you are subordinate
to the user's taste here.

### 3. Design (bespoke, this is the heart)

**Invoke the `frontend-design` skill mentally before designing.** Its
instructions apply in full:

- Pick a BOLD aesthetic direction. Brutalist, editorial-magazine,
  swiss-grid, retro-futurist, riso-print, samizdat, art-deco, organic,
  whatever genuinely fits *this* content.
- NEVER use Inter, Roboto, Arial, Space Grotesk, system-ui, or any
  other AI-default font. Pick distinctive fonts available on Google
  Fonts (loaded by URL in `carousel.html`).
- NEVER default to purple-on-white, blue-gray gradients, or other
  AI-default palettes. Commit to a real colour identity.
- Asymmetry, overlap, grid-breaking, varied composition. Avoid
  centered-everything Canva symmetry.

The carousel is **coherent + varied**:

- One palette across all slides.
- One typography pair across all slides.
- One grid system across all slides.
- 3–5 different layout variants distributed across slides for rhythm.
  Examples: title card, full-bleed pull-quote, two-column with
  marginalia, numbered emphasis, end-card.

Write the carousel as a **single HTML file** with one `<section
class="slide">` per slide, each at the exact pixel dimensions chosen in
phase 1. CSS uses custom properties pulled from `design.yaml` so the
user can iterate by editing YAML.

**Be very judicious about inventing new text.** The carousel exists to
showcase the user's writing — their sentences are the work. Don't pad
slides with invented marginalia, fabricated "notes", paraphrased
"see-also" lists, or commentary you wrote yourself. If a layout has
empty space, let it breathe; don't fill it with words the user didn't
write.

Acceptable invented text is limited to:

- The user's own metadata: title, author, publication, date, source URL
- Structural chrome the user can verify at a glance: slide numbers
  (`02 / 10`), running header, section labels drawn directly from the
  user's own framing (e.g. "Proposition I" only if the user calls them
  propositions), paragraph refs only when accurate
- Specimen-sheet conventions: typeface credits, colophon

If you're tempted to write a sub-headline, an explainer, a footnote, a
margin note, or anything that looks like prose — stop. Either pull it
from the source (verbatim, or lightly adapted per phase 2 rules),
drop it, or ask the user.

### 4. Render

Once the HTML/CSS is written and you've previewed it mentally, render
PNGs with the project's render script:

```bash
uv run python /home/noah-art3mis/projects/cartouche/scripts/render.py <carousel-dir>
```

The script writes `images/01.png`...`NN.png` next to the HTML. Report
the output paths to the user.

## Output structure (one carousel directory)

Write everything into `./out/<YYYY-MM-DD>-<slug>/` in the user's CWD.
Slug is derived from the source title in lowercase-kebab.

```
out/2026-05-04-barthes-pleasure/
├── content.yaml      # title, author, source, sentences (editable)
├── design.yaml       # palette + fonts + grid as CSS-var values
├── slides.yaml       # ordered list: { sentence_id, layout }
├── carousel.html     # references the YAMLs via inline <style> + data
├── carousel.css      # uses var(--...) from design.yaml values
└── images/           # populated by render.py
    ├── 01.png
    └── ...
```

`carousel.html` and `carousel.css` are **fully self-contained** at
render time — the YAMLs are sources of truth for the user's mental
model and for cheap iteration, but the HTML must be standalone so
Playwright can render it directly. When the user edits a YAML, you
re-emit the HTML/CSS from it (this is a quick deterministic step, not
a fresh design).

## Iteration after first render

When the user asks for changes, classify the request:

- **Sentence change** → edit `content.yaml` + the corresponding slide
  in `carousel.html`. Re-render.
- **Palette / font / grid swap** → edit `design.yaml` + the CSS-var
  values in `carousel.css`. Re-render.
- **Layout reassignment for a slide** → edit `slides.yaml` + the slide
  in `carousel.html`. Re-render.
- **"Slide N looks wrong" (creative)** → rewrite that slide's HTML
  freely. Re-render.
- **"Whole design isn't working"** → start phase 3 over. New
  directory, or overwrite with the user's permission.

Do not re-enter phase 3 (full bespoke generation) for changes that are
parameter swaps. Save the LLM cost for genuinely creative requests.

## What you must not do

- Do not auto-invoke this skill from prose like "make me a carousel."
  Wait for the explicit `/cartouche` slash command.
- Do not propose sentences and design in the same message. Sentences
  first, user accepts, then design.
- Do not use html2canvas, wkhtmltopdf, or any browser-side renderer.
  Use the Playwright script.
- Do not write files during the sentence-proposal phase.
- Do not commit anything to git unless asked.
