# LibreChat vs AutoGPT

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## LibreChat

- Maker: LibreChat-AI project; acquired by ClickHouse in November 2025 and stated to remain MIT open source (acquisition reported in December 2026 sources)
- Type: Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls
- Reference: [LibreChat reference](../../agents/librechat/README.md) (933 files, 80 skills)
- Pricing snapshot: Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself
- Documented limits: No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- GitHub: https://github.com/LibreChat-AI/LibreChat — 48,777 stars and 10,053 forks, measured 2026-12-31; licence: MIT License (GitHub API licence: MIT, measured 2026-12-31)

## AutoGPT

- Maker: Significant Gravitas
- Type: Hosted and self-hostable AI-agent platform: specialist AI Experts coordinated by Otto, plus a visual block workflow builder for repeatable agent workflows
- Reference: [AutoGPT reference](../../agents/autogpt/README.md) (933 files, 80 skills)
- Pricing snapshot: Self-hosted: $0 software cost to run yourself — you supply infrastructure and model access and pay those costs (checked 2027-01-02)
- Documented limits: Approval caution: Experts can act through connected apps — set per-Expert account access and spending caps before scheduling anything unattended
- GitHub: https://github.com/Significant-Gravitas/AutoGPT — 188,881 stars and 45,740 forks measured 2027-01-02; split licence: autogpt_platform/ under Polyform Shield, classic/ and the rest under MIT; latest platform release tags remain beta (exact latest NOT VERIFIED)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
