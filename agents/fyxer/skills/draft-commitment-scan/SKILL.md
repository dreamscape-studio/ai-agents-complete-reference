---
name: fyxer-draft-commitment-scan
description: Scan every draft for dates, prices, and promises and check each against the source thread before sending. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Draft commitment scan — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Scan every draft for dates, prices, and promises and check each against the source thread before sending.

## Inputs

- draft queue
- source threads

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the commitment scan notes format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

A named human reads the exact draft, checks names, numbers, dates, and attachments against the source thread, and presses send personally. Fyxer never sends email on your behalf, so any workflow that appears to auto-send is a misconfiguration to stop and fix.

## Evidence of completion

- The commitment scan notes exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the commitment scan notes were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final commitment scan notes are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Draft quality in your tone is a vendor claim, not a guarantee; tone-matching can make a wrong commitment sound confident.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
