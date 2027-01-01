# Structured data

[Repository home](../README.md)

Build on this reference without scraping Markdown:

- [agents.json](agents.json) — every agent: maker, type, GitHub status, dated pricing snapshot, documented limits, categories, skills. NOT VERIFIED where unconfirmed.
- [packs.json](packs.json) — one-command skill pack index.
- [../catalog.json](../catalog.json) — the full searchable catalog of every item in the repository.

All data is MIT licensed, English only, and regenerated with each release. Most files carry a versioned `schema` name inside; a few legacy files do not yet. Endpoint paths in `api/index.json` are repository-root-relative (for example `data/api/agents.json`), not relative to the index file. `data/agents.json` and `data/packs.json` mirror `data/api/agents.json` and `data/api/packs.json`; the `data/api/` copies are canonical.

- [api/index.json](api/index.json) — public static data API directory (agents, pricing, packs, use-case packs, comparisons).
- [price-history.json](price-history.json) and [price-changes.xml](price-changes.xml) — documented price-change history and RSS alerts.
- [skill-quality.json](skill-quality.json) — latest automatic skill-quality report.

Catalog `counts` semantics: most keys are exact catalogued-item counts; `agents` counts agents (55) while agent-tree files are catalogued individually, `comparisons` counts top-level comparisons (41) while 1,485 pair pages are catalogued individually, `guides` counts guide pages including one framework page (`docs/frameworks/google-adk-js.md`) classified as a guide, and excludes the guides index, and `capabilities` counts capability pages that are not yet catalogued. Summing `counts` therefore does not equal the catalogued-item total.
