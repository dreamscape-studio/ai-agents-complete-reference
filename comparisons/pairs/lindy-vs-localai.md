# Lindy vs LocalAI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Lindy

- Maker: Crivello Corp, doing business as Lindy (founder/CEO Flo Crivello per Lindy material)
- Type: Hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools
- Reference: [Lindy reference](../../agents/lindy/README.md) (801 files, 80 skills)
- Pricing snapshot: Official pages conflicted on 2026-12-25 — verify in workspace Billing before purchase; Homepage version: free to start with $50 credits for 7 days; Team from $49.99/month per active user, 5,000 credits each pooled; top-ups $10 per 1,000 credits; Enterprise custom; Pricing-page version: Plus $29.99/month per user (3,000 credits), Pro $99.99 (15,000), Max $199.99 (35,000), Enterprise custom
- Documented limits: Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat; No permanent free plan; free credits/trial last 7 days
- GitHub: No official public product repository found as of 2026-12-25

## LocalAI

- Maker: LocalAI community (mudler)
- Type: Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs
- Reference: [LocalAI reference](../../agents/localai/README.md) (801 files, 80 skills)
- Pricing snapshot: Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED); Running costs: your hardware, electricity and model downloads; GPU optional; Model costs: none for local weights, but each model's licence governs commercial use
- Documented limits: More an engine and platform than a turnkey consumer assistant: setup and model choice are on you; Model licences vary and some bar commercial use; the MIT code licence does not cover weights
- GitHub: https://github.com/mudler/LocalAI — 51,232 stars and 4,764 forks, measured 2026-12-30; licence: MIT for the LocalAI code, model weights and backends under their own licences

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
