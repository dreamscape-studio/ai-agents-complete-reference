# Ask Proxy vs goose

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Ask Proxy

- Maker: Peacock Parent, Inc.; founder and CEO Christine Landis
- Type: Hosted SMS/text personal agent; personal and work versions
- Reference: [Ask Proxy reference](../../agents/ask-proxy/README.md) (801 files, 80 skills)
- Pricing snapshot: Personal: $29/month billed annually ($348/year), unlimited texting and proactive support (checked 2026-12-29); Personal month-to-month: $39/month, cancel anytime; First 30 messages free; a trial allowance, not a free tier
- Documented limits: Texting-first surface: rich documents, code and long-form work need another channel; Usage and proactive behaviour depend on the connected phone number and plan
- GitHub: No official public product repository found as of 2026-12-25; no star count claimed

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
