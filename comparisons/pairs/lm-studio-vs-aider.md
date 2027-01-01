# LM Studio vs Aider

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## LM Studio

- Maker: Element Labs, Inc. (founded by Yagil Burowski)
- Type: Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs
- Reference: [LM Studio reference](../../agents/lm-studio/README.md) (889 files, 80 skills)
- Pricing snapshot: LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware
- Documented limits: Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- GitHub: Desktop app is proprietary; official org lmstudio-ai open-source components measured 2026-12-30: lms CLI 5,538 stars, lmstudio-js 1,832, mlx-engine 1,218, lmstudio-python 899, all MIT

## Aider

- Maker: Aider-AI (created by Paul Gauthier)
- Type: Open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM
- Reference: [Aider reference](../../agents/aider/README.md) (889 files, 80 skills)
- Pricing snapshot: Snapshot checked 2026-12-28: Aider itself is free open-source software under Apache-2.0, with no Aider subscription or seat price found on its official site
- Documented limits: A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings
- GitHub: Aider-AI/aider on GitHub: 50,656 stars and 5,228 forks, Apache License 2.0, measured 2026-12-31

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
