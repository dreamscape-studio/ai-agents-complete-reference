---
name: fyxer-deadline-label-design
description: Design deadline-driven labels for filing, closing, or renewal dates so urgency is visible in the inbox. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Deadline label design — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Design deadline-driven labels for filing, closing, or renewal dates so urgency is visible in the inbox.

## Inputs

- deadline types
- label preset

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the deadline label scheme, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Read-only ask: no approval needed to read the answer, but a human verifies it against the source thread or recording before acting on it.

## Evidence of completion

- The deadline label scheme exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the deadline label scheme were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final deadline label scheme are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Retrieval completeness across old mail and meetings is NOT VERIFIED; absence from an answer is not proof of absence.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
