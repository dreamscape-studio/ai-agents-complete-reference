# Manus vs Open WebUI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Manus

- Maker: Butterfly Effect (Singapore-headquartered; founded by Xiao Hong, Ji Yichao and Zhang Tao). Meta agreed to acquire it in Dec 2025; China's regulator blocked the deal in Apr 2026 and Manus reported resuming independent operation on 2026-09-01
- Type: Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API
- Reference: [Manus reference](../../agents/manus/README.md) (801 files, 80 skills)
- Pricing snapshot: Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations; Pro: from $20/month or $17/month billed annually; 4,000 credits/month, larger sizes reported; Manus 2.0 and 2.0 Max, Wide Research, 20 tasks/automations; Max: from $200/month or $167/month billed annually; 40,000 credits/month, larger sizes reported; pay-as-you-go overflow, priority support
- Documented limits: Credit system with no fixed published per-task price; cost predictability is weak; Free tier uses a lighter model with low concurrency/automation caps
- GitHub: No official public product repository found as of 2026-12-25

## Open WebUI

- Maker: Open WebUI Inc. (project created by Timothy Jaeryang Baek)
- Type: Self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls
- Reference: [Open WebUI reference](../../agents/open-webui/README.md) (801 files, 80 skills)
- Pricing snapshot: Self-hosted standard use: $0 — free for unlimited end users with original Open WebUI branding intact; you pay only for your server and any model APIs you connect; Rebranding/white-labelling: free only at 50 or fewer end users in a rolling 30-day period, with written permission, or under an enterprise licence; Enterprise licence: custom quoted price, no public price list found in December 2026 checks — NOT VERIFIED exact price; required for white-labelling above 50 users and enterprise-exclusive offerings such as Terminals
- Documented limits: Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT; Enterprise pricing is not published (custom quote) — NOT VERIFIED; budget holders must contact the vendor
- GitHub: https://github.com/open-webui/open-webui — 162,490 stars and 23,524 forks, measured 2026-12-30; licence: Open WebUI License: BSD-3-Clause plus a branding clause (source-available, not OSI-approved open source; GitHub API licence NOASSERTION, measured 2026-12-30). Code up to v0.6.5 remains BSD-3-Clause

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
