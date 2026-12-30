# rabbit OS3 vs Letta

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## rabbit OS3

- Maker: rabbit inc. (founded by Jesse Lyu)
- Type: Cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware
- Reference: [rabbit OS3 reference](../../agents/rabbit-os3/README.md) (801 files, 80 skills)
- Pricing snapshot: New accounts: one-time free rabbit-hosted usage plus 30 free phone minutes, no card/key required; Rabbit-hosted plans: $20/month (30 phone minutes/week), $99/month (60/week), $199/month (120/week); Weekly usage allowance refreshes Friday 12:00 UTC, no carry-over; five-hour short-term limits also apply; exact task allowance unpublished
- Documented limits: High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes; Hybrid cloud design: chats, memory and task content pass through rabbit/model provider even when execution is local
- GitHub: No official public product repository found as of 2026-12-25

## Letta

- Maker: Letta (formerly MemGPT)
- Type: Stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted
- Reference: [Letta reference](../../agents/letta/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0/month, up to 3 stateful agents, 5 MiB per memory repository, bring your own API keys or coding plan, credits purchasable (official docs pricing, checked 2026-12-30); Pro: $20/month including $20/month credits for any model plus remote sandboxes, up to 20 agents, 50 MiB per memory repository; Teams Pro: $20/seat/month with shared agents and access control; Enterprise: custom, with RBAC and SAML/OIDC SSO
- Documented limits: Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly); Fast-moving product: MemGPT/V1-era tutorials are stale and AgentFile export/import was removed
- GitHub: https://github.com/letta-ai/letta-code — 4,102 stars, measured 2026-12-30; licence: Apache License 2.0 for the Letta Code harness. The legacy letta-ai/letta V1 server is retired; its star count is not used here (NOT VERIFIED today)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
