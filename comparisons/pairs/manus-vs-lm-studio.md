# Manus vs LM Studio

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Manus

- Maker: Butterfly Effect (Singapore-headquartered; founded by Xiao Hong, Ji Yichao and Zhang Tao). Meta agreed to acquire it in Dec 2025; China's regulator blocked the deal in Apr 2026 and Manus reported resuming independent operation on 2026-09-01
- Type: Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API
- Reference: [Manus reference](../../agents/manus/README.md) (933 files, 80 skills)
- Pricing snapshot: Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations
- Documented limits: Credit system with no fixed published per-task price; cost predictability is weak
- GitHub: No official public product repository found as of 2026-12-25

## LM Studio

- Maker: Element Labs, Inc. (founded by Yagil Burowski)
- Type: Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs
- Reference: [LM Studio reference](../../agents/lm-studio/README.md) (933 files, 80 skills)
- Pricing snapshot: LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware
- Documented limits: Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- GitHub: Desktop app is proprietary; official org lmstudio-ai open-source components measured 2026-12-30: lms CLI 5,538 stars, lmstudio-js 1,832, mlx-engine 1,218, lmstudio-python 899, all MIT

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
