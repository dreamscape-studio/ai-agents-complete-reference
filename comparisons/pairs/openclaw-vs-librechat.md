# OpenClaw vs LibreChat

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## OpenClaw

- Maker: OpenClaw project / OpenClaw Foundation (originally created by Peter Steinberger per secondary sources)
- Type: Open-source, self-hosted personal-agent platform (MIT)
- Reference: [OpenClaw reference](../../agents/openclaw/README.md) (801 files, 80 skills)
- Pricing snapshot: OpenClaw software: $0 under the MIT licence; No official paid tier or hosted-service price identified; You may separately pay for model APIs/subscriptions, hosting/VPS, hardware, electricity and third-party services
- Documented limits: You own installation, updates, configuration, backups and security hardening; Broad host/account access means mistakes or compromise can affect files, credentials, messages and connected services
- GitHub: [openclaw/openclaw](https://github.com/openclaw/openclaw) — 397,066 stars, 83,308 forks, MIT, measured 2026-12-30 via GitHub API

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
