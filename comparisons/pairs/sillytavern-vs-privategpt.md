# SillyTavern vs PrivateGPT

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## SillyTavern

- Maker: SillyTavern community
- Type: Locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model
- Reference: [SillyTavern reference](../../agents/sillytavern/README.md) (889 files, 80 skills)
- Pricing snapshot: Software: $0 — always free and open source under AGPL-3.0; no hosted service and no paid tier (checked 2026-12-30)
- Documented limits: Frontend only: it ships no model, so you must connect a backend or API key before anything answers
- GitHub: https://github.com/SillyTavern/SillyTavern — 37,277 stars and 6,957 forks, measured 2026-12-31; licence: AGPL-3.0 (TavernAI 1.2.8 portions MIT; bundled fonts, icons and libraries under their own licences)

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
