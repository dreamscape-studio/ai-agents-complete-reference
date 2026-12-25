---
name: grok-bot-access-revocation-drill-skill
description: Run revocation drills for connectors, members, and grants with verification. Use with Grok Bot via the named Bot.
---

# Access revocation drill skill — Grok Bot

[Grok Bot reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Run revocation drills for connectors, members, and grants with verification.

## Inputs

- access registers
- test accounts

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give the named Bot the inputs and the exact shape of the revocation drill record, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Review each connector or MCP server's scope before authorising, and record who approved it. Shared sign-ins mean one Bot's login is every Bot's login.

## Evidence of completion

- The revocation drill record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the revocation drill record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final revocation drill record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- MCP server trustworthiness depends on the operator; model selection per Bot task is NOT VERIFIED.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
