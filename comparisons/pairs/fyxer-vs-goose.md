# Fyxer vs goose

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Fyxer

- Maker: Fyxer AI Limited (official information page lists founders Richard Hollingsworth, Archie Hollingsworth, and Matthew Ffrench; launch 2024)
- Type: Hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them
- Reference: [Fyxer reference](../../agents/fyxer/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0, 400 credits/month, 3 personal Spaces; metered actions pause when credits run out (checked 2026-12-29); Pro: $49/person/month monthly billing, or $37/person/month billed annually; 3,000 credits per paid member/month after launch offer; Team: $99/person/month monthly billing, or $64/person/month billed annually; 6,000 pooled credits per paid member/month
- Documented limits: NOT VERIFIED
- GitHub: No official public product repository found as of 2026-12-25, so no star count is given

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
