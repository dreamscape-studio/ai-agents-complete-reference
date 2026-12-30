# Comma vs goose

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Comma

- Maker: AFK Inc. per the official GitHub README (App Store seller: AFK AI, Inc.; relationship NOT VERIFIED)
- Type: Hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks
- Reference: [Comma reference](../../agents/comma/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0/month; unlimited chat on the included free model; bring your own key for advanced models; Comma Personal: $9.90/month excluding tax; unlimited chat, one hosted model and monthly credits; Team Workspace: $80/seat/month; 80,000 credits/seat/month shared pool
- Documented limits: Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan; No credit rollover; no mid-month tier change for new Personal subscriptions
- GitHub: [AFK-surf/Comma](https://github.com/AFK-surf/Comma) — 866 stars, 77 forks, AGPL-3.0, measured 2026-12-30 via GitHub API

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
