# Manus vs SillyTavern

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Manus

- Maker: Butterfly Effect (Singapore-headquartered; founded by Xiao Hong, Ji Yichao and Zhang Tao). Meta agreed to acquire it in Dec 2025; China's regulator blocked the deal in Apr 2026 and Manus reported resuming independent operation on 2026-09-01
- Type: Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API
- Reference: [Manus reference](../../agents/manus/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations; Pro: from $20/month or $17/month billed annually; 4,000 credits/month, larger sizes reported; Manus 2.0 and 2.0 Max, Wide Research, 20 tasks/automations; Max: from $200/month or $167/month billed annually; 40,000 credits/month, larger sizes reported; pay-as-you-go overflow, priority support
- Documented limits: Credit system with no fixed published per-task price; cost predictability is weak; Free tier uses a lighter model with low concurrency/automation caps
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
