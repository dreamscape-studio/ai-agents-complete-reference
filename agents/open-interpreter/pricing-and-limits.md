# Open Interpreter — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Open Interpreter or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Pricing snapshot, 2026-12-27

- Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees
- Interpreter app (desktop) and terminal agent: $0, free to download and use with a local model or your own provider; provider usage charged separately by that provider
- Hosted-model subscription tiers (formerly reported Desktop Pro $20/month, Business $60/month): described as past/former in the official privacy policy updated 2026-12-29; not offered on the official homepage checked 2026-12-31
- Current paid tier, if any: NOT VERIFIED on official pages checked 2026-12-31

Prices are a dated snapshot from official/public sources; confirm at checkout or on the official site before paying. NOT VERIFIED where marked.

## Documented limits

- Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals
- Prompt injection via repository instructions, web content, MCP tools or skills can steer the agent; least privilege and review remain necessary
- Quality depends heavily on the chosen model and harness; low-cost models are less reliable on ambiguous long-horizon work
- Product-line confusion: Rust terminal agent, desktop app, legacy Python project and dormant 01 device work are distinct
- Former hosted-model service routed requests through Open Interpreter servers with logs kept up to 30 days (official privacy policy, past tense, updated 2026-12-29); desktop control availability NOT VERIFIED

## Cost discipline

- Decide your monthly ceiling before heavy use, not after the bill.
- Test with low-stakes tasks while you learn what Open Interpreter actually costs you in money, time and corrections.
- Re-check pricing monthly; agent pricing changes quietly and often.
