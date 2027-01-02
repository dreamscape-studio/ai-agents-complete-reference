# Jan vs LibreChat

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Jan

- Maker: Menlo Research
- Type: Open-source local-first desktop AI assistant and model runner (Apache-2.0)
- Reference: [Jan reference](../../agents/jan/README.md) (933 files, 80 skills)
- Pricing snapshot: Jan desktop app: $0, open source; no paid desktop tier verified
- Documented limits: Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS
- GitHub: Official repository janhq/jan: 46,975 stars, 3,404 forks, measured 2026-12-31 via GitHub API

## LibreChat

- Maker: LibreChat-AI project; acquired by ClickHouse in November 2025 and stated to remain MIT open source (acquisition reported in December 2026 sources)
- Type: Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls
- Reference: [LibreChat reference](../../agents/librechat/README.md) (933 files, 80 skills)
- Pricing snapshot: Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself
- Documented limits: No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- GitHub: https://github.com/LibreChat-AI/LibreChat — 48,777 stars and 10,053 forks, measured 2026-12-31; licence: MIT License (GitHub API licence: MIT, measured 2026-12-31)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
