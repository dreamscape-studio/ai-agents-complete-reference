# Genspark vs Letta

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Genspark

- Maker: MainFunc Inc. / Genspark (co-founders reported as Eric Jing and Kay Zhu, 2023); core agent: Super Agent
- Type: General-purpose AI workspace / multi-agent productivity platform
- Reference: [Genspark reference](../../agents/genspark/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0 — 100 credits/day up to a lifetime free-credit allowance, 1 GB AI Drive, limited models/agents, Speakly 4,000 words/week; Plus: $24.99/month or $19.99/month billed annually ($239.99/year) — from 10,000 credits/month, 50 GB AI Drive, weekly Free Quota, commercial use; Pro: $249.99/month or $199.99/month billed annually ($2,399.99/year) — from 125,000 credits/month, 1 TB AI Drive, 10x Plus Free Quota, commercial use
- Documented limits: Credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply; Free plan is effectively a capped trial: daily credits end permanently once the lifetime allowance is used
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
