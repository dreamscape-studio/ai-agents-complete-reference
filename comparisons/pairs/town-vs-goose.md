# Town vs goose

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Town

- Maker: Town.com, Inc. (co-founded by Jean-Denis Greze and Tony Vincent); the assistant is called a Townie
- Type: Hosted work-focused personal assistant/agent, one per user, with team plans
- Reference: [Town reference](../../agents/town/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0 forever, no card; 30 chat messages/month, weekly morning briefing, 7-day Pro trial on signup; Starter: $15/month billed monthly; 1,250 credits/month, 2 custom daily routines; Pro: $49/month per user billed annually; 5,000 credits/month, unlimited custom routines, overage $0.044/credit
- Documented limits: Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked; Free tier is tightly capped; custom routines/triggers and assistant collaboration are paywalled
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
