# Town vs Aider

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Town

- Maker: Town.com, Inc. (co-founded by Jean-Denis Greze and Tony Vincent); the assistant is called a Townie
- Type: Hosted work-focused personal assistant/agent, one per user, with team plans
- Reference: [Town reference](../../agents/town/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0 forever, no card; 30 chat messages/month, weekly morning briefing, 7-day Pro trial on signup; Starter: $15/month billed monthly; 1,250 credits/month, 2 custom daily routines; Pro: $49/month per user billed annually; 5,000 credits/month, unlimited custom routines, overage $0.044/credit
- Documented limits: Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked; Free tier is tightly capped; custom routines/triggers and assistant collaboration are paywalled
- GitHub: No official public product repository found as of 2026-12-25

## Aider

- Maker: Aider-AI (created by Paul Gauthier)
- Type: Open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM
- Reference: [Aider reference](../../agents/aider/README.md) (801 files, 80 skills)
- Pricing snapshot: Snapshot checked 2026-12-28: Aider itself is free open-source software under Apache-2.0, with no Aider subscription or seat price found on its official site; Lowest self-serve monthly Aider price: $0 USD; Hosted LLM use is paid separately to the chosen provider, normally by token usage on the user's own API key
- Documented limits: A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings; Hosted-model token costs vary with repository context, added files, chat history, and model choice, so monthly spend is not fixed
- GitHub: Aider-AI/aider on GitHub: 50,651 stars and 5,227 forks, Apache License 2.0, measured 2026-12-30

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
