# Public data API

[Repository home](../README.md) · [Guides](../guides/README.md)

Static JSON, MIT licensed, served from GitHub Pages and raw GitHub. No key,
no rate limit beyond GitHub's own. Dated snapshots; NOT VERIFIED where
unconfirmed.

| Endpoint | Contents |
|---|---|
| [data/api/index.json](../data/api/index.json) | Endpoint directory |
| [data/api/agents.json](../data/api/agents.json) | 55 agents: maker, type, pricing, limits, skills |
| [data/api/pricing.json](../data/api/pricing.json) | Lowest documented monthly figure per agent |
| [data/api/packs.json](../data/api/packs.json) | One-command agent skill packs |
| [data/api/use-case-packs.json](../data/api/use-case-packs.json) | 16 use-case packs with skill paths |
| [data/api/comparisons.json](../data/api/comparisons.json) | 1,485 pairwise comparison pages |
| [catalog.json](../catalog.json) | Every catalog item |
| [data/price-history.json](../data/price-history.json) | Pricing snapshot history |
| [data/price-changes.xml](../data/price-changes.xml) | RSS feed of documented price changes |
| [data/skill-quality.json](../data/skill-quality.json) | Latest automatic skill-quality report |

Example:

```bash
curl -s https://raw.githubusercontent.com/dreamscape-studio/ai-agents-complete-reference/main/data/api/pricing.json
```

## catalog.json counts

The `counts` object in `catalog.json` holds headline collection counts (skills, prompts, templates, scripts, bundles, connectors, agents and similar top-level collections, as measured on disk). It is not a per-type census of `items` and does not sum to the catalog total: agent reference files, pairwise comparison pages, packs and other item types are counted in `items` itself. Use `len(items)` for the catalog total and count `items[].type` for a per-type breakdown.
