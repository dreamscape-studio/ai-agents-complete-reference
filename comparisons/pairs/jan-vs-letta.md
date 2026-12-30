# Jan vs Letta

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Jan

- Maker: Menlo Research
- Type: Open-source local-first desktop AI assistant and model runner (Apache-2.0)
- Reference: [Jan reference](../../agents/jan/README.md) (801 files, 80 skills)
- Pricing snapshot: Jan desktop app: $0, open source; no paid desktop tier verified; Local models: no Jan subscription fee; owner pays for hardware, storage and electricity; Cloud models, search and MCP services: paid by the user to the chosen provider; exact prices NOT VERIFIED here
- Documented limits: Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS; Offline applies to local-model use; cloud providers, web search/fetch, downloads and external MCP services send data outside the machine
- GitHub: Official repository janhq/jan: 46,953 stars, 3,397 forks, measured 2026-12-30 via GitHub API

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
