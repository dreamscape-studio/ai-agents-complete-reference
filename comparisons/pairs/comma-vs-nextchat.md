# Comma vs NextChat

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Comma

- Maker: AFK Inc. per the official GitHub README (App Store seller: AFK AI, Inc.; relationship NOT VERIFIED)
- Type: Hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks
- Reference: [Comma reference](../../agents/comma/README.md) (889 files, 80 skills)
- Pricing snapshot: Free: $0/month; unlimited chat on the included free model; bring your own key for advanced models
- Documented limits: Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan
- GitHub: [AFK-surf/Comma](https://github.com/AFK-surf/Comma) — 867 stars, 78 forks, AGPL-3.0, measured 2026-12-31 via GitHub API

## NextChat

- Maker: NextChat (ChatGPTNextWeb)
- Type: Open-source multi-provider AI chat client for web, desktop and mobile: one-click or Docker deployment with your own API keys, prompt masks, plugins, artifacts and optional MCP — with a stale-release security warning (see limits)
- Reference: [NextChat reference](../../agents/nextchat/README.md) (889 files, 80 skills)
- Pricing snapshot: Open-source self-deployment: $0 software cost under MIT — you pay for hosting (for example Vercel/Docker) and your own provider API usage
- Documented limits: DO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment
- GitHub: https://github.com/ChatGPTNextWeb/NextChat — 88,968 stars and 58,026 forks, measured 2027-01-01; licence: MIT; latest tagged release v2.16.1 (2025-07-29), which is STALE relative to main: the unauthenticated-MCP fix merged to main on 2026-10-20 (PR #6889, hardened by PR #6921) is in no tagged release as of 2027-01-01

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
