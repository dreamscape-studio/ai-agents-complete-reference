# Fyxer vs LM Studio

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Fyxer

- Maker: Fyxer AI Limited (official information page lists founders Richard Hollingsworth, Archie Hollingsworth, and Matthew Ffrench; launch 2024)
- Type: Hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them
- Reference: [Fyxer reference](../../agents/fyxer/README.md) (933 files, 80 skills)
- Pricing snapshot: Free: $0, 400 credits/month, 3 personal Spaces; metered actions pause when credits run out (checked 2026-12-29)
- Documented limits: Shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar
- GitHub: No official public product repository found as of 2026-12-25, so no star count is given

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
