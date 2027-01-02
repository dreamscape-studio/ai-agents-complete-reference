# Boardy vs LM Studio

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Boardy

- Maker: NOT VERIFIED
- Type: Closed AI introduction service reached by message, email, and optional call; no public product API found (NOT VERIFIED as a formal statement — no official API/SDK page was found on 2026-12-25)
- Reference: [Boardy reference](../../agents/boardy/README.md) (933 files, 80 skills)
- Pricing snapshot: Free: talking to Boardy and receiving introductions cost nothing (checked 2026-12-29)
- Documented limits: You do not browse profiles or pick matches; Boardy decides fit, and the right person may not be in its network yet
- GitHub: No official public product repository found as of 2026-12-25; no star count is claimed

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
