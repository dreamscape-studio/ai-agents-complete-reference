# Ollie vs LocalAI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Ollie

- Maker: Confabulation Corporation
- Type: Hosted text-message family/personal assistant — SHUT DOWN effective 2026-11-06
- Reference: [Ollie reference](../../agents/ollie/README.md) (801 files, 80 skills)
- Pricing snapshot: No current price: Ollie shut down on 2026-11-06; billing was to be cancelled with refunds for partial/unused months; (Historical) Free: $0/month, 50 messages/month plus 6/day; (Historical) Everyday: $25/month, 150 messages/month plus 10/day, one subscription per family group, top-ups $0.30/message
- Documented limits: Service is closed; it cannot be adopted as a current product; The shutdown is a continuity-risk lesson for hosted agents holding family memory
- GitHub: No official public product repository found as of 2026-12-25

## LocalAI

- Maker: LocalAI community (mudler)
- Type: Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs
- Reference: [LocalAI reference](../../agents/localai/README.md) (801 files, 80 skills)
- Pricing snapshot: Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED); Running costs: your hardware, electricity and model downloads; GPU optional; Model costs: none for local weights, but each model's licence governs commercial use
- Documented limits: More an engine and platform than a turnkey consumer assistant: setup and model choice are on you; Model licences vary and some bar commercial use; the MIT code licence does not cover weights
- GitHub: https://github.com/mudler/LocalAI — 51,232 stars and 4,764 forks, measured 2026-12-30; licence: MIT for the LocalAI code, model weights and backends under their own licences

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
