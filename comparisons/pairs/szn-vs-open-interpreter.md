# szn vs Open Interpreter

[All pairwise comparisons](README.md) · [Repository home](../../README.md)

Dated snapshot checked 2026-12-30 from [data/agents.json](../../data/agents.json). NOT VERIFIED where unconfirmed. This page compares documented facts only; it is not a hands-on benchmark.

## szn

- Maker: Nomadic Futures, Inc. (associated with Nikhil Gupta, formerly of Apple Siri / Apple Intelligence); pronounced 'season'
- Type: Hosted messaging-first personal assistant/agent, early preview / invitation-gated in sources checked
- Reference: [szn reference](../../agents/szn/README.md) (801 files, 80 skills)
- Pricing snapshot: Unpublished / NOT VERIFIED; Secondary sources reported free during early preview in Sep-Nov 2026; another audit found invitation gating and no readable price; Terms reportedly allow recurring paid plans billed in advance, but no paid price was found
- Documented limits: Platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented; Invitation/access-code gating; unclear country eligibility, usage caps and spending/approval rules
- GitHub: No official public product repository found as of 2026-12-25

## Open Interpreter

- Maker: Open Interpreter project, created by Killian Lucas
- Type: Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app
- Reference: [Open Interpreter reference](../../agents/open-interpreter/README.md) (801 files, 80 skills)
- Pricing snapshot: Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees; Desktop Free: $0/month reported by third-party summaries: NOT VERIFIED on an official pricing page; Desktop Pro: $20/month reported by third-party summaries: NOT VERIFIED on an official pricing page
- Documented limits: Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals; Prompt injection via repository instructions, web content, MCP tools or skills can steer the agent; least privilege and review remain necessary
- GitHub: Official repository openinterpreter/openinterpreter: 69,159 stars, 5,958 forks, measured 2026-12-30 via GitHub

## Cost note

Compare the dated pricing snapshots above and confirm on official pages before paying; free tiers and usage caps change quietly.

## Decide in one week

Run the same five real tasks on both, score completion and corrections, test data export/deletion, and keep the one whose documented limits fit your volume. See [use-case guides](../../guides/choose-agent/README.md).
