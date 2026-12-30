# Town vs Jan

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Town

- Maker: Town.com, Inc. (co-founded by Jean-Denis Greze and Tony Vincent); the assistant is called a Townie
- Type: Hosted work-focused personal assistant/agent, one per user, with team plans
- Reference: [Town reference](../../agents/town/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0 forever, no card; 30 chat messages/month, weekly morning briefing, 7-day Pro trial on signup; Starter: $15/month billed monthly; 1,250 credits/month, 2 custom daily routines; Pro: $49/month per user billed annually; 5,000 credits/month, unlimited custom routines, overage $0.044/credit
- Documented limits: Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked; Free tier is tightly capped; custom routines/triggers and assistant collaboration are paywalled
- GitHub: No official public product repository found as of 2026-12-25

## Jan

- Maker: Menlo Research
- Type: Open-source local-first desktop AI assistant and model runner (Apache-2.0)
- Reference: [Jan reference](../../agents/jan/README.md) (801 files, 80 skills)
- Pricing snapshot: Jan desktop app: $0, open source; no paid desktop tier verified; Local models: no Jan subscription fee; owner pays for hardware, storage and electricity; Cloud models, search and MCP services: paid by the user to the chosen provider; exact prices NOT VERIFIED here
- Documented limits: Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS; Offline applies to local-model use; cloud providers, web search/fetch, downloads and external MCP services send data outside the machine
- GitHub: Official repository janhq/jan: 46,953 stars, 3,397 forks, measured 2026-12-30 via GitHub API

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
