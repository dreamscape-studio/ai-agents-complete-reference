# Town vs SillyTavern

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Town

- Maker: Town.com, Inc. (co-founded by Jean-Denis Greze and Tony Vincent); the assistant is called a Townie
- Type: Hosted work-focused personal assistant/agent, one per user, with team plans
- Reference: [Town reference](../../agents/town/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0 forever, no card; 30 chat messages/month, weekly morning briefing, 7-day Pro trial on signup; Starter: $15/month billed monthly; 1,250 credits/month, 2 custom daily routines; Pro: $49/month per user billed annually; 5,000 credits/month, unlimited custom routines, overage $0.044/credit
- Documented limits: Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked; Free tier is tightly capped; custom routines/triggers and assistant collaboration are paywalled
- GitHub: No official public product repository found as of 2026-12-25

## SillyTavern

- Maker: SillyTavern community
- Type: Locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model
- Reference: [SillyTavern reference](../../agents/sillytavern/README.md) (801 files, 80 skills)
- Pricing snapshot: Software: $0 — always free and open source under AGPL-3.0; no hosted service and no paid tier (checked 2026-12-30); Local backend: $0 per token on your own hardware; Cloud backend: whatever your API provider charges; SillyTavern adds no markup
- Documented limits: Frontend only: it ships no model, so you must connect a backend or API key before anything answers; Steep learning curve by design; not a ready-to-chat general assistant
- GitHub: https://github.com/SillyTavern/SillyTavern — 37,242 stars and 6,949 forks, measured 2026-12-30; licence: AGPL-3.0 (TavernAI 1.2.8 portions MIT; bundled fonts, icons and libraries under their own licences)

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
