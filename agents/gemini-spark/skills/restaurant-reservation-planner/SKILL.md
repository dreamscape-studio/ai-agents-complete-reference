---
name: gemini-spark-restaurant-reservation-planner
description: Compare restaurants and prepare a reservation request with date, party size, and dietary needs. Use with Gemini Spark via a Gemini Task thread.
---

# Restaurant reservation planner — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Compare restaurants and prepare a reservation request with date, party size, and dietary needs.

## Inputs

- date and party
- preferences

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give a Gemini Task thread the inputs and the exact shape of the reservation request pack, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The reservation request pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the reservation request pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final reservation request pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
