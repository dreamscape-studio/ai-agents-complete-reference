# NextChat vs AutoGPT

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-02 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## NextChat

- Maker: NextChat (ChatGPTNextWeb)
- Type: Open-source multi-provider AI chat client for web, desktop and mobile: one-click or Docker deployment with your own API keys, prompt masks, plugins, artifacts and optional MCP — with a stale-release security warning (see limits)
- Reference: [NextChat reference](../../agents/nextchat/README.md) (933 files, 80 skills)
- Pricing snapshot: Open-source self-deployment: $0 software cost under MIT — you pay for hosting (for example Vercel/Docker) and your own provider API usage
- Documented limits: DO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment
- GitHub: https://github.com/ChatGPTNextWeb/NextChat — 88,968 stars and 58,026 forks, measured 2027-01-01; licence: MIT; latest tagged release v2.16.1 (2025-07-29), which is STALE relative to main: the unauthenticated-MCP fix merged to main on 2026-10-20 (PR #6889, hardened by PR #6921) is in no tagged release as of 2027-01-01

## AutoGPT

- Maker: Significant Gravitas
- Type: Hosted and self-hostable AI-agent platform: specialist AI Experts coordinated by Otto, plus a visual block workflow builder for repeatable agent workflows
- Reference: [AutoGPT reference](../../agents/autogpt/README.md) (933 files, 80 skills)
- Pricing snapshot: Self-hosted: $0 software cost to run yourself — you supply infrastructure and model access and pay those costs (checked 2027-01-02)
- Documented limits: Approval caution: Experts can act through connected apps — set per-Expert account access and spending caps before scheduling anything unattended
- GitHub: https://github.com/Significant-Gravitas/AutoGPT — 188,881 stars and 45,740 forks measured 2027-01-02; split licence: autogpt_platform/ under Polyform Shield, classic/ and the rest under MIT; latest platform release tags remain beta (exact latest NOT VERIFIED)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
