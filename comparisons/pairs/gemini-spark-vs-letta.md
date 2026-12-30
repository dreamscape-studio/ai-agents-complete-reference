# Gemini Spark vs Letta

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Gemini Spark

- Maker: Google
- Type: Managed cloud personal agent inside the Gemini app (mobile, Mac, web)
- Reference: [Gemini Spark reference](../../agents/gemini-spark/README.md) (801 files, 80 skills)
- Pricing snapshot: Tasks in Gemini (successor to Gemini Spark) is free of charge; Google stated on 2026-12-14 that everyday tasks were already free in 190+ countries (checked 2026-12-29); Available everywhere Gemini Apps are supported except the EEA, Nigeria, Switzerland, and the UK; 18+, personal Google Account, History on; work/school accounts not supported; Optional US Google AI subscriptions raise Tasks access: AI Plus $4.99/month, AI Pro $19.99/month, AI Ultra 5x $99.99/month, AI Ultra 20x $199.99/month
- Documented limits: Up to 15 tasks running at a given time; a schedule will not run while 15 are already running.; Compute-based usage limits factor in prompt complexity, features used, and chat length; limits refresh every five hours until a weekly cap (May 2026 subscription post) and increase with higher subscriptions.
- GitHub: No official public product repository found as of 2026-12-25; no star count claimed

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
