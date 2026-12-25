---
name: gemini-spark-code-file-generator
description: Generate small code files with tests, README, and licence notes, reviewed before use. Use with Gemini Spark via a Gemini Task thread.
---

# Code file generator — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Generate small code files with tests, README, and licence notes, reviewed before use.

## Inputs

- feature spec
- language choice

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give a Gemini Task thread the inputs and the exact shape of the code file pack, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

A human approves the exact final text, file, or listing and its audience before posting, submitting, or sharing publicly.

## Evidence of completion

- The code file pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the code file pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final code file pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Generated files and images can contain factual or visual errors; unsourced output is a draft until checked.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
