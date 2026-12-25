---
name: gemini-spark-apartment-viewing-coordinator
description: Coordinate apartment viewings from listings, calendar availability, and travel time, with questions per property. Use with Gemini Spark via a Gemini Task thread.
---

# Apartment viewing coordinator — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Coordinate apartment viewings from listings, calendar availability, and travel time, with questions per property.

## Inputs

- listing list
- availability
- budget

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give a Gemini Task thread the inputs and the exact shape of the viewing schedule pack, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Confirm date, time zone, attendees, and location before the event is created, moved, or cancelled. A schedule will not run while 15 tasks are already running, so check capacity for time-critical work.

## Evidence of completion

- The viewing schedule pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the viewing schedule pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final viewing schedule pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether free and paid tiers differ in schedule precision or concurrency is NOT VERIFIED; the 15 running-task cap is documented.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
