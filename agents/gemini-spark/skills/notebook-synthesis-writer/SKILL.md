---
name: gemini-spark-notebook-synthesis-writer
description: Synthesise Notebook sources into a structured brief with citations per claim. Use with Gemini Spark via a Gemini Task thread.
---

# Notebook synthesis writer — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Synthesise Notebook sources into a structured brief with citations per claim.

## Inputs

- notebook sources
- question

## Steps

1. Write the skill as a contract: inputs, steps, synthesis brief, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

Read-only proactive checks cannot send, edit, browse, or run third-party apps; still verify dates and amounts against the cited source before acting.

## Evidence of completion

- The synthesis brief exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the synthesis brief were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final synthesis brief are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Current default model for every plan and region is NOT VERIFIED; the app model menu is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
