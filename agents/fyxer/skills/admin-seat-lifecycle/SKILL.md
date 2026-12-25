---
name: fyxer-admin-seat-lifecycle
description: Run seat joiner, mover, and leaver steps so access follows role changes automatically. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Admin seat lifecycle — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Run seat joiner, mover, and leaver steps so access follows role changes automatically.

## Inputs

- seat register
- HR triggers

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the seat lifecycle record, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

The account owner connects only their own Gmail or Outlook inbox and calendar. Shared or group mailboxes are unsupported; do not work around that by connecting a shared account as if it were personal.

## Evidence of completion

- The seat lifecycle record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the seat lifecycle record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final seat lifecycle record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact OAuth scopes are NOT VERIFIED from public official pages; review them on the consent screen during procurement.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
