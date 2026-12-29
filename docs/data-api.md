# Public data API

[Repository home](../README.md) · [Guides](../guides/README.md)

Static JSON, MIT licensed, served from GitHub Pages and raw GitHub. No key,
no rate limit beyond GitHub's own. Dated snapshots; NOT VERIFIED where
unconfirmed.

| Endpoint | Contents |
|---|---|
| [data/api/index.json](../data/api/index.json) | Endpoint directory |
| [data/api/agents.json](../data/api/agents.json) | 46 agents: maker, type, pricing, limits, skills |
| [data/api/pricing.json](../data/api/pricing.json) | Lowest documented monthly figure per agent |
| [data/api/packs.json](../data/api/packs.json) | One-command agent skill packs |
| [data/api/use-case-packs.json](../data/api/use-case-packs.json) | 16 use-case packs with skill paths |
| [data/api/comparisons.json](../data/api/comparisons.json) | 1,035 pairwise comparison pages |
| [catalog.json](../catalog.json) | Every catalog item |
| [data/price-history.json](../data/price-history.json) | Pricing snapshot history |
| [data/price-changes.xml](../data/price-changes.xml) | RSS feed of documented price changes |
| [data/skill-quality.json](../data/skill-quality.json) | Latest automatic skill-quality report |

Example:

```bash
curl -s https://raw.githubusercontent.com/dreamscape-studio/ai-agents-complete-reference/main/data/api/pricing.json
```
