# Folk vs LM Studio

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Folk

- Maker: Nozomio Labs; legal name Nozomio, Inc. in privacy policy and terms
- Type: Hosted messaging-native personal agent with characters, memory, skills, and a private cloud computer / sandbox per account (some accounts, per privacy policy)
- Reference: [Folk reference](../../agents/folk/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: no card, subscription, or trial required to chat with characters, create characters, or play stories; daily usage limits apply and may differ by region (checked 2026-12-29); folk+ optional add-on (extras such as more call time, no ads): $7.99/week or $14.99/month in the US per the official FAQ; purchase screen shows local price and renewal terms; Accounts without a paid plan may see labelled sponsored cards; subscriptions started before folk became free continue until cancelled
- Documented limits: Character/chat-first surface: task execution depth beyond chat is NOT VERIFIED; Daily usage limits apply and may differ by region
- GitHub: NOT VERIFIED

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
