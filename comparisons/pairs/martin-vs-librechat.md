# Martin vs LibreChat

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Martin

- Maker: DCWU, Inc. (App Store provider; developer name Martin AI). Founded 2023, Y Combinator Summer 2023
- Type: Personal AI assistant / executive-assistant style agent for one individual, reachable across communication channels
- Reference: [Martin reference](../../agents/martin/README.md) (801 files, 80 skills)
- Pricing snapshot: Basic: $21/month billed yearly or $35/month billed monthly — basic models, limited proactive actions, 2 tasks at a time; Pro: $30/month billed yearly or $49/month billed monthly — most advanced models, unlimited proactive actions and custom tasks; 7-day free trial, cancel anytime; no permanent free plan listed
- Documented limits: No free plan; Basic limited to 2 tasks at a time, limited proactive actions, basic models; Key background features are Pro-only
- GitHub: No official public product repository found as of 2026-12-25

## LibreChat

- Maker: LibreChat-AI project; acquired by ClickHouse in November 2025 and stated to remain MIT open source (acquisition reported in December 2026 sources)
- Type: Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls
- Reference: [LibreChat reference](../../agents/librechat/README.md) (801 files, 80 skills)
- Pricing snapshot: Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself; No standard hosted plan: you run it yourself and pay for hosting/infrastructure plus each model provider through your own API keys, or use local models at hardware cost only; Enterprise/support: no paid enterprise edition, support plan or per-seat tariff published as of 2026-12-29 — NOT VERIFIED that any exists; do not budget for one
- Documented limits: No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check); Model usage is billed separately by each provider; a free interface does not mean free inference unless local models are used
- GitHub: https://github.com/LibreChat-AI/LibreChat — 48,749 stars and 10,049 forks, measured 2026-12-30; licence: MIT License (GitHub API licence: MIT, measured 2026-12-30)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
