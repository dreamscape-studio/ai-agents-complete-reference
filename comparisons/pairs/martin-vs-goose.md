# Martin vs goose

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Martin

- Maker: DCWU, Inc. (App Store provider; developer name Martin AI). Founded 2023, Y Combinator Summer 2023
- Type: Personal AI assistant / executive-assistant style agent for one individual, reachable across communication channels
- Reference: [Martin reference](../../agents/martin/README.md) (801 files, 80 skills)
- Pricing snapshot: Basic: $21/month billed yearly or $35/month billed monthly — basic models, limited proactive actions, 2 tasks at a time; Pro: $30/month billed yearly or $49/month billed monthly — most advanced models, unlimited proactive actions and custom tasks; 7-day free trial, cancel anytime; no permanent free plan listed
- Documented limits: No free plan; Basic limited to 2 tasks at a time, limited proactive actions, basic models; Key background features are Pro-only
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
