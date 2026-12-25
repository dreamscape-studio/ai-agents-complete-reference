---
name: grok-bot-bot-retirement-skill
description: Retire a Bot: export, revoke, reassign routines, delete, verify. Use with Grok Bot via the named Bot.
---

# Bot retirement skill — Grok Bot

[Grok Bot reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Retire a Bot: export, revoke, reassign routines, delete, verify.

## Inputs

- Bot details
- routine list

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the retirement record format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

Export or back up files from the cloud computer before deletion, and confirm the exact paths. A Bot with terminal access can remove more than the file you named if the instruction is loose.

## Evidence of completion

- The retirement record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the retirement record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final retirement record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Recovery of deleted cloud-computer files and retention after cancellation are NOT VERIFIED here; keep your own backups.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
