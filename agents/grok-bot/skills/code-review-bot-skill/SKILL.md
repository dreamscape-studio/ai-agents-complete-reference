---
name: grok-bot-code-review-bot-skill
description: Review code changes for tests, risk, and scope before merge. Use with Grok Bot via the named Bot.
---

# Code review Bot skill — Grok Bot

[Grok Bot reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Review code changes for tests, risk, and scope before merge.

## Inputs

- change diff
- test results

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give the named Bot the inputs and the exact shape of the code review notes, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

A named reviewer approves the exact post, page, or document and its audience. Auto-review is a safety net, not an editor.

## Evidence of completion

- The code review notes exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the code review notes were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final code review notes are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Country availability list is NOT VERIFIED here; generated content can be wrong in ways that read confidently.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
