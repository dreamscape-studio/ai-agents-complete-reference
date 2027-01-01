# Personal.ai vs NextChat

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2027-01-01 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Personal.ai

- Maker: Human AI Labs, Inc. (founded 2020 by Suman Kanuganti, Sharon Zhang and Kristie Kaiser)
- Type: Identity-bound AI memory and personal-intelligence platform: a personal model trained on your own messages and documents, now positioned mainly as MODEL-4 infrastructure for telecom operators
- Reference: [Personal.ai reference](../../agents/personal-ai/README.md) (889 files, 80 skills)
- Pricing snapshot: Official pricing page published no consumer plans or prices in the latest available copy (crawled 2026-12-17; live status NOT VERIFIED on 2026-12-31); MODEL-4 pricing is sales-led and current terms are NOT VERIFIED
- Documented limits: No transparent self-serve pricing: the official pricing page publishes no consumer plans; buying is sales-led
- GitHub: No official public product repository verified as of 2026-12-27; no star count claimed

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
