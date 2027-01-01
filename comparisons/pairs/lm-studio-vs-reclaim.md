# LM Studio vs Reclaim

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## LM Studio

- Maker: Element Labs, Inc. (founded by Yagil Burowski)
- Type: Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs
- Reference: [LM Studio reference](../../agents/lm-studio/README.md) (889 files, 80 skills)
- Pricing snapshot: LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware
- Documented limits: Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- GitHub: Desktop app is proprietary; official org lmstudio-ai open-source components measured 2026-12-30: lms CLI 5,538 stars, lmstudio-js 1,832, mlx-engine 1,218, lmstudio-python 899, all MIT

## Reclaim

- Maker: Dropbox (Reclaim.ai)
- Type: AI calendar and scheduling assistant layered on Google Calendar or Outlook that auto-schedules focus time, habits, tasks, buffers and smart meetings by priority
- Reference: [Reclaim reference](../../agents/reclaim/README.md) (889 files, 80 skills)
- Pricing snapshot: Lite: free forever, 1 user — 1-week scheduling range, up to 2 connected calendars, 1 Scheduling Link, 1 Habit, Google Tasks
- Documented limits: Auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly
- GitHub: No official public product repository found as of 2026-12-31; proprietary SaaS (Dropbox), no open-source licence, no star count claimed

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
