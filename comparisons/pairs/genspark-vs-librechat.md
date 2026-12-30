# Genspark vs LibreChat

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Genspark

- Maker: MainFunc Inc. / Genspark (co-founders reported as Eric Jing and Kay Zhu, 2023); core agent: Super Agent
- Type: General-purpose AI workspace / multi-agent productivity platform
- Reference: [Genspark reference](../../agents/genspark/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0 — 100 credits/day up to a lifetime free-credit allowance, 1 GB AI Drive, limited models/agents, Speakly 4,000 words/week; Plus: $24.99/month or $19.99/month billed annually ($239.99/year) — from 10,000 credits/month, 50 GB AI Drive, weekly Free Quota, commercial use; Pro: $249.99/month or $199.99/month billed annually ($2,399.99/year) — from 125,000 credits/month, 1 TB AI Drive, 10x Plus Free Quota, commercial use
- Documented limits: Credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply; Free plan is effectively a capped trial: daily credits end permanently once the lifetime allowance is used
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
