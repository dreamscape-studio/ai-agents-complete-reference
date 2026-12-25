---
name: fyxer-uploaded-recording-intake
description: Process an uploaded recording into summary and actions, checking consent and credit cost first. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Uploaded recording intake — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Process an uploaded recording into summary and actions, checking consent and credit cost first.

## Inputs

- recording file
- consent evidence

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the uploaded recording summary, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

The meeting host confirms participant notification and consent wording before the notetaker joins, and honours any decline or removal request immediately. Recording-consent law varies by place and sector and remains your obligation.

## Evidence of completion

- The uploaded recording summary exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the uploaded recording summary were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final uploaded recording summary are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact retention for recordings and transcripts is NOT VERIFIED; some marketing pages describe email-content storage differently from the help centre, which states 12-month copies.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
