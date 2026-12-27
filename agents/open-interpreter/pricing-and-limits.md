# Open Interpreter — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Open Interpreter or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Pricing snapshot, 2026-12-27

- Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees
- Desktop Free: $0/month reported by third-party summaries: NOT VERIFIED on an official pricing page
- Desktop Pro: $20/month reported by third-party summaries: NOT VERIFIED on an official pricing page
- Desktop Business/custom: $60/month and custom pricing reported by third parties; per-user terms NOT VERIFIED

Prices are a dated snapshot from official/public sources; confirm at checkout or on the official site before paying. NOT VERIFIED where marked.

## Documented limits

- Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals
- Prompt injection via repository instructions, web content, MCP tools or skills can steer the agent; least privilege and review remain necessary
- Quality depends heavily on the chosen model and harness; low-cost models are less reliable on ambiguous long-horizon work
- Product-line confusion: Rust terminal agent, desktop app, legacy Python project and dormant 01 device work are distinct
- Hosted-model requests are routed through Open Interpreter servers and logged up to 30 days per official docs; desktop control availability NOT VERIFIED

## Cost discipline

- Decide your monthly ceiling before heavy use, not after the bill.
- Test with low-stakes tasks while you learn what Open Interpreter actually costs you in money, time and corrections.
- Re-check pricing monthly; agent pricing changes quietly and often.
