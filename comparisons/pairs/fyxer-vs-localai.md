# Fyxer vs LocalAI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Fyxer

- Maker: Fyxer AI Limited (official information page lists founders Richard Hollingsworth, Archie Hollingsworth, and Matthew Ffrench; launch 2024)
- Type: Hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them
- Reference: [Fyxer reference](../../agents/fyxer/README.md) (933 files, 80 skills)
- Pricing snapshot: Free: $0, 400 credits/month, 3 personal Spaces; metered actions pause when credits run out (checked 2026-12-29)
- Documented limits: Shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar
- GitHub: No official public product repository found as of 2026-12-25, so no star count is given

## LocalAI

- Maker: LocalAI community (mudler)
- Type: Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs
- Reference: [LocalAI reference](../../agents/localai/README.md) (933 files, 80 skills)
- Pricing snapshot: Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED)
- Documented limits: More an engine and platform than a turnkey consumer assistant: setup and model choice are on you
- GitHub: https://github.com/mudler/LocalAI — 51,246 stars and 4,761 forks, measured 2026-12-31; licence: MIT for the LocalAI code, model weights and backends under their own licences

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
