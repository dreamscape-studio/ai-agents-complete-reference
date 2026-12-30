# Lindy vs goose

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Lindy

- Maker: Crivello Corp, doing business as Lindy (founder/CEO Flo Crivello per Lindy material)
- Type: Hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools
- Reference: [Lindy reference](../../agents/lindy/README.md) (801 files, 80 skills)
- Pricing snapshot: Official pages conflicted on 2026-12-25 — verify in workspace Billing before purchase; Homepage version: free to start with $50 credits for 7 days; Team from $49.99/month per active user, 5,000 credits each pooled; top-ups $10 per 1,000 credits; Enterprise custom; Pricing-page version: Plus $29.99/month per user (3,000 credits), Pro $99.99 (15,000), Max $199.99 (35,000), Enterprise custom
- Documented limits: Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat; No permanent free plan; free credits/trial last 7 days
- GitHub: No official public product repository found as of 2026-12-25

## goose

- Maker: Agentic AI Foundation (Linux Foundation); originally created by Block
- Type: Open-source local general-purpose AI agent with desktop app, CLI and API, MCP-native and model-agnostic
- Reference: [goose reference](../../agents/goose/README.md) (801 files, 80 skills)
- Pricing snapshot: goose software: $0 under Apache-2.0; Cloud models: pay your provider's token prices; local models: $0 API cost; No goose subscription documented as of 2026-12-26
- Documented limits: It can run real shell commands: wrong approvals can damage files or leak data; review before allowing; Quality and cost depend entirely on the model you connect; local models may be weaker
- GitHub: aaif-goose/goose (Apache-2.0): 58,372 stars, 6,867 forks, measured 2026-12-30 via GitHub API

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
