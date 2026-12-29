# Comma vs LibreChat

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-29 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Comma

- Maker: AFK Inc. per the official GitHub README (App Store seller: AFK AI, Inc.; relationship NOT VERIFIED)
- Type: Hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks
- Reference: [Comma reference](../../agents/comma/README.md) (757 files, 80 skills)
- Pricing snapshot: Free: $0/month; unlimited chat on the included free model; bring your own key for advanced models
- Documented limits: Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan
- GitHub: [AFK-surf/Comma](https://github.com/AFK-surf/Comma) — 866 stars, 77 forks, AGPL-3.0, measured 2026-12-29 via GitHub API

## LibreChat

- Maker: LibreChat-AI project; acquired by ClickHouse in November 2025 and stated to remain MIT open source (acquisition reported in December 2026 sources)
- Type: Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls
- Reference: [LibreChat reference](../../agents/librechat/README.md) (757 files, 80 skills)
- Pricing snapshot: Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself
- Documented limits: No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- GitHub: https://github.com/LibreChat-AI/LibreChat — 48,713 stars and 10,039 forks, measured 2026-12-29; licence: MIT License (GitHub API licence: MIT, measured 2026-12-29)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
