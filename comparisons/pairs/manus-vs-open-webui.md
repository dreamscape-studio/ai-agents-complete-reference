# Manus vs Open WebUI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-29 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Manus

- Maker: Butterfly Effect (Singapore-headquartered; founded by Xiao Hong, Ji Yichao and Zhang Tao). Meta agreed to acquire it in Dec 2025; China's regulator blocked the deal in Apr 2026 and Manus reported resuming independent operation on 2026-09-01
- Type: Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API
- Reference: [Manus reference](../../agents/manus/README.md) (757 files, 80 skills)
- Pricing snapshot: Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations
- Documented limits: Credit system with no fixed published per-task price; cost predictability is weak
- GitHub: No official public product repository found as of 2026-12-25

## Open WebUI

- Maker: Open WebUI Inc. (project created by Timothy Jaeryang Baek)
- Type: Self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls
- Reference: [Open WebUI reference](../../agents/open-webui/README.md) (757 files, 80 skills)
- Pricing snapshot: Self-hosted standard use: $0 — free for unlimited end users with original Open WebUI branding intact; you pay only for your server and any model APIs you connect
- Documented limits: Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT
- GitHub: https://github.com/open-webui/open-webui — 162,387 stars and 23,520 forks, measured 2026-12-29; licence: Open WebUI License: BSD-3-Clause plus a branding clause (source-available, not OSI-approved open source; GitHub API licence NOASSERTION, measured 2026-12-29). Code up to v0.6.5 remains BSD-3-Clause

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
