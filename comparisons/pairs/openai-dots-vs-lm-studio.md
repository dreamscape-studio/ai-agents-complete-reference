# OpenAI dots vs LM Studio

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## OpenAI dots

- Maker: OpenAI
- Type: Hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser
- Reference: [OpenAI dots reference](../../agents/openai-dots/README.md) (801 files, 80 skills)
- Pricing snapshot: Dots are not sold standalone; one dot is included with ChatGPT Plus at $20/month billed monthly, 18+ in supported regions, rollout may not have reached every eligible account (checked 2026-12-29); Included with ChatGPT Pro: $100/month (Pro 100), $200/month (Pro 200), $500/month (Pro 500), billed monthly; ChatGPT Business Standard: $20/seat/month billed annually or $25/seat/month monthly; Business Premium: $100/seat/month billed annually or $125/seat/month monthly
- Documented limits: NOT VERIFIED
- GitHub: No official public product repository found as of 2026-12-25; no star count is claimed. An unrelated third-party repository also named "dots" exists and is not OpenAI's product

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
