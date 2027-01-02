# Comma vs PrivateGPT

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Comma

- Maker: AFK Inc. per the official GitHub README (App Store seller: AFK AI, Inc.; relationship NOT VERIFIED)
- Type: Hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks
- Reference: [Comma reference](../../agents/comma/README.md) (933 files, 80 skills)
- Pricing snapshot: Free: $0/month; unlimited chat on the included free model; bring your own key for advanced models
- Documented limits: Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan
- GitHub: [AFK-surf/Comma](https://github.com/AFK-surf/Comma) — 867 stars, 78 forks, AGPL-3.0, measured 2026-12-31 via GitHub API

## PrivateGPT

- Maker: Zylon
- Type: Open-source private AI API layer for local models: document ingestion, retrieval with citations (RAG), tools, MCP connectors and database/CSV access behind a Claude-style messages API — a developer backend, not a general-purpose assistant
- Reference: [PrivateGPT reference](../../agents/privategpt/README.md) (933 files, 80 skills)
- Pricing snapshot: PrivateGPT open source: $0 software cost under Apache-2.0 — you pay for hardware/hosting and the local models you run
- Documented limits: Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product
- GitHub: https://github.com/zylon-ai/private-gpt — 57,706 stars and 7,648 forks, measured 2027-01-01; licence: Apache-2.0; latest release v1.0.1 (2026-06-18)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
