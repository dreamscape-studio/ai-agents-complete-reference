# Manus vs LibreChat

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Manus

- Maker: Butterfly Effect (Singapore-headquartered; founded by Xiao Hong, Ji Yichao and Zhang Tao). Meta agreed to acquire it in Dec 2025; China's regulator blocked the deal in Apr 2026 and Manus reported resuming independent operation on 2026-09-01
- Type: Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API
- Reference: [Manus reference](../../agents/manus/README.md) (889 files, 80 skills)
- Pricing snapshot: Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations
- Documented limits: Credit system with no fixed published per-task price; cost predictability is weak
- GitHub: No official public product repository found as of 2026-12-25

## LibreChat

- Maker: LibreChat-AI project; acquired by ClickHouse in November 2025 and stated to remain MIT open source (acquisition reported in December 2026 sources)
- Type: Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls
- Reference: [LibreChat reference](../../agents/librechat/README.md) (889 files, 80 skills)
- Pricing snapshot: Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself
- Documented limits: No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- GitHub: https://github.com/LibreChat-AI/LibreChat — 48,777 stars and 10,053 forks, measured 2026-12-31; licence: MIT License (GitHub API licence: MIT, measured 2026-12-31)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
