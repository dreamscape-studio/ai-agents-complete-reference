# Open Interpreter vs Open WebUI

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## Open Interpreter

- Maker: Open Interpreter project, created by Killian Lucas
- Type: Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app
- Reference: [Open Interpreter reference](../../agents/open-interpreter/README.md) (801 files, 80 skills)
- Pricing snapshot: Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees; Desktop Free: $0/month reported by third-party summaries: NOT VERIFIED on an official pricing page; Desktop Pro: $20/month reported by third-party summaries: NOT VERIFIED on an official pricing page
- Documented limits: Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals; Prompt injection via repository instructions, web content, MCP tools or skills can steer the agent; least privilege and review remain necessary
- GitHub: Official repository openinterpreter/openinterpreter: 69,159 stars, 5,958 forks, measured 2026-12-30 via GitHub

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
