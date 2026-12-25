---
name: gemini-spark-internship-deadline-pipeline
description: Track internship listings, deadlines, and application status in one sheet. Use with Gemini Spark via a Gemini Task thread.
---

# Internship deadline pipeline — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Track internship listings, deadlines, and application status in one sheet.

## Inputs

- listing sources
- deadlines

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give a Gemini Task thread the inputs and the exact shape of the internship tracker sheet, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Approve the exact message, recipient, and attachments at the confirmation prompt before anything is sent. Never enter sign-in, payment, or sensitive details directly in the task thread; take over the browser for those fields.

## Evidence of completion

- The internship tracker sheet exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the internship tracker sheet were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final internship tracker sheet are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- The feature is experimental; Google warns mistakes and unintended actions are possible, and prompt injection from email, sites, or documents is a documented risk.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
