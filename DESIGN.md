# Design system — site and banner

One locked spec for every rendered surface in this repo (site pages,
banner, social preview). Written 2026-12-28 after the site was judged
primitive: design rules existed in the studio skills but were never
applied to this page. This file is the application. Any future release
that regenerates site pages MUST build from these tokens and pass
`tools/design_gate.py`; regenerating the old inline style is a
regression, not a refresh.

## Direction (chosen, two discarded)

Three directions were considered: (A) editorial atlas — serif display,
ruled sections, index numbers; (B) navy dashboard — stat tiles, dense
cards; (C) minimal docs — plain text column. Chosen: A with B's stat
band. Discarded directions are not averaged back in.

Thesis: this is a reference atlas, not a SaaS landing page. It should
look like a well-set index volume: solid navy, gold hairlines, serif
headlines, mono labels, numbers that are measured or absent.

## Tokens (normative, implemented in site/site.css)

Colours (semantic, no raw hex in pages):
- `--bg #081120` page, `--surface #0d1b31` cards/header/footer,
  `--surface-2 #122540` hover, `--line #24395c` borders.
- `--text #eef2f8`, `--muted #a9bad2`, `--faint #7e93b3`.
- `--gold #d4af37` rules/accents, `--gold-bright #ffd970` links/hover,
  `--on-gold #1a1405` text on gold.
- Contrast (measured, WCAG): text/bg 16.82, muted/bg 9.57, faint/bg
  6.04, muted/surface 8.73, faint/surface 5.51, gold-bright/surface
  12.65, on-gold/gold 8.71. All text pairs >= 4.5.

Type: serif display (Georgia stack, licence-free system fonts only —
no webfont downloads), sans body 16px/1.6, mono for kickers/labels/
counts. H1 clamp 34–58px, H2 clamp 24–32px. No tracked-caps eyebrow
over every heading; kicker only in masthead and footer columns.

Spacing: one scale 4/8/12/16/24/32/48/64. Radius 10px cards, pill
only for nav chips and the one primary button. Borders 1px solid;
the gold section rule is 2px. No gradients, no glass, no glow, no
shadows, no identical metric-card grid (stats are a ruled band).

## Section rules (one reference job per section)

- Masthead: kicker, serif title, one-sentence lede with measured
  numbers, nav chips (one gold primary = GitHub), stat band.
- Search is the primary job: first section, large input, type filter,
  mono result count, designed empty state, results as a 2-column grid
  on desktop / 1 column on phone. Loading and no-results are distinct.
- Agent index: chip grid with mono file/skill counts, never a wall of
  inline links separated by dots.
- Calculator: labelled inputs, table in a scroll wrapper, tabular
  numbers, within/over never colour-alone (words carry the meaning).
- CTA: one promise, one gold button, one reassurance line.
- Footer: wordmark, link columns (Explore / Data / Project), legal
  line with unofficial + MIT + dated-pricing honesty.

## Accessibility and performance budget

- Focus visible (2px gold outline), skip link, labels on every input,
  targets >= 44px, `prefers-reduced-motion` disables motion (there is
  almost none by design), no scroll hijack, no autoplay.
- RTL: logical properties only; Arabic interface strings keep working.
- Budget: one shared stylesheet (~9 KB), zero webfonts, zero images
  on the index, catalog script stays lazy-loaded. Page must be usable
  before catalog.js arrives.

## Counts are generated facts

Every number on a surface (agents, catalog items, skills, comparisons,
files, version) must match the measured tree at release time, from one
counting pass, deduped. A stale count is a design defect, same class
as a broken layout. `tools/design_gate.py` checks the surfaces
against the tree and fails on stale numbers, inline legacy styles,
missing stylesheet links, and banned defaults (gradient/glass).
