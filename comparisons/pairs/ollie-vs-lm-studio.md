# Ollie vs LM Studio

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Ollie

- Maker: Confabulation Corporation
- Type: Hosted text-message family/personal assistant — SHUT DOWN effective 2026-11-06
- Reference: [Ollie reference](../../agents/ollie/README.md) (801 files, 80 skills)
- Pricing snapshot: No current price: Ollie shut down on 2026-11-06; billing was to be cancelled with refunds for partial/unused months; (Historical) Free: $0/month, 50 messages/month plus 6/day; (Historical) Everyday: $25/month, 150 messages/month plus 10/day, one subscription per family group, top-ups $0.30/message
- Documented limits: Service is closed; it cannot be adopted as a current product; The shutdown is a continuity-risk lesson for hosted agents holding family memory
- GitHub: No official public product repository found as of 2026-12-25

## LM Studio

- Maker: Element Labs, Inc. (founded by Yagil Burowski)
- Type: Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs
- Reference: [LM Studio reference](../../agents/lm-studio/README.md) (801 files, 80 skills)
- Pricing snapshot: LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware; Bionic Free: $0/month, local models, offline voice transcription, LM Link up to 5 devices, limited web search; Bionic+: $20/month, US-hosted open-weight cloud models, web search and page extraction, LM Link up to 20 devices
- Documented limits: Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT; Hardware-bound quality and speed: small local models are far weaker than frontier cloud models at tool calling and long-context reasoning
- GitHub: Desktop app is proprietary; official org lmstudio-ai open-source components measured 2026-12-30: lms CLI 5,538 stars, lmstudio-js 1,832, mlx-engine 1,218, lmstudio-python 899, all MIT

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
