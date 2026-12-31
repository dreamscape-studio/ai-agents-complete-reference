# Growth plan

Checked 2026-12-31.

## Adding material
- New skills/scripts/templates only under permissive licences (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, CC0, or CC-BY-4.0 with attribution) with source, author and licence recorded in ATTRIBUTION.md and in the item header; or original work marked as such.
- Quality gate: real usable item (when to use, steps, outputs, limits), no filler, no duplicates, English only, no private data.
- Scripts safety gate: no external sending, no deleting, no secrets; compile/syntax check before adding.
- Rejections are logged with reasons (licence / quality / safety / duplicate).

## Cadence
- One deep expansion release daily (preparation 06:11, delivery 10:11 Africa/Cairo): review and fix first, then expand every agent equally and add new agents, updating indexes, ATTRIBUTION.md, README counts (measured numbers only) and CHANGELOG.md.
- Verified fixes to published surfaces publish immediately as patches; they are never held for the next daily release.
- Capability pages updated when the product changes; unofficial status and honest limits stay explicit.

## Releases
- Major: the daily expansion wave. Patch: verified fixes published immediately.
- Every release: bump VERSION, regenerate measured counts, badges, catalog, site and graphics, write the RELEASE-NOTES.md section, pass `scripts/dev/verify_repo.py` and `tools/design_gate.py`, push, create the GitHub Release marked Latest, then re-run verification to a full pass with no warning and confirm the public Latest and site counts match.

## Graphics history
- Current graphics regenerate every release from measured counts with `tools/generate_graphics.py` (banner, social preview SVG+PNG 1280x640, skills-by-category, structure-v<major>, repo-structure, growth-v<major>, growth-by-release).
- `assets/structure-v13.svg` to `structure-v19.svg` and `assets/growth-v13.svg` to `growth-v19.svg` are kept as release history; only the current major (v20) is linked from the README.
