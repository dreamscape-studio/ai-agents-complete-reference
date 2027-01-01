# LibreChat vs PrivateGPT

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## LibreChat

- Maker: LibreChat-AI project; acquired by ClickHouse in November 2025 and stated to remain MIT open source (acquisition reported in December 2026 sources)
- Type: Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls
- Reference: [LibreChat reference](../../agents/librechat/README.md) (889 files, 80 skills)
- Pricing snapshot: Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself
- Documented limits: No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- GitHub: https://github.com/LibreChat-AI/LibreChat — 48,777 stars and 10,053 forks, measured 2026-12-31; licence: MIT License (GitHub API licence: MIT, measured 2026-12-31)

## PrivateGPT

- Maker: Zylon
- Type: Open-source private AI API layer for local models: document ingestion, retrieval with citations (RAG), tools, MCP connectors and database/CSV access behind a Claude-style messages API — a developer backend, not a general-purpose assistant
- Reference: [PrivateGPT reference](../../agents/privategpt/README.md) (889 files, 80 skills)
- Pricing snapshot: PrivateGPT open source: $0 software cost under Apache-2.0 — you pay for hardware/hosting and the local models you run
- Documented limits: Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product
- GitHub: https://github.com/zylon-ai/private-gpt — 57,706 stars and 7,648 forks, measured 2027-01-01; licence: Apache-2.0; latest release v1.0.1 (2026-06-18)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
