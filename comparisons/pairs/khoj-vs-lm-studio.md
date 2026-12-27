# Khoj vs LM Studio

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-27 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Khoj

- Maker: Khoj Inc. and open-source contributors
- Type: Self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations
- Reference: [Khoj reference](../../agents/khoj/README.md) (669 files, 80 skills)
- Pricing snapshot: Self-hosted software: $0 licence fee under AGPL-3.0
- Documented limits: Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali
- GitHub: khoj-ai/khoj (AGPL-3.0); about 39,000 GitHub stars reported 2026-12-26 (approximate, third-party count)

## LM Studio

- Maker: Element Labs, Inc. (founded by Yagil Burowski)
- Type: Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs
- Reference: [LM Studio reference](../../agents/lm-studio/README.md) (669 files, 80 skills)
- Pricing snapshot: LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware
- Documented limits: Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- GitHub: Desktop app is proprietary; official org lmstudio-ai open-source components measured 2026-12-27: lms CLI ~5.5k stars, lmstudio-js ~1.8k, mlx-engine ~1.2k, lmstudio-python ~900

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
