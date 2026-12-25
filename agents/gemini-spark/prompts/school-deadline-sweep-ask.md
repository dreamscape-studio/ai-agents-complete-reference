# School deadline sweep ask — Gemini Spark

[Gemini Spark reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Ask for every school form, fee, and event deadline in the next thirty days.

## Copy-ready prompt

> Ask for every school form, fee, and event deadline in the next thirty days.

## Inputs

- school mail
- date window

## Steps

1. Replace every bracketed field; a prompt sent with placeholders teaches the agent to guess.
2. Send it in a Gemini Task thread and read the whole answer before acting on any part of it.
3. Open the cited sources for dates, amounts, and names in the school deadline list.
4. If the answer is thin, narrow the scope or date window rather than repeating it louder.
5. Save the version that worked, with its date, where you will find it next time.

## Approval gate

Confirm date, time zone, attendees, and location before the event is created, moved, or cancelled. A schedule will not run while 15 tasks are already running, so check capacity for time-critical work.

## Evidence of completion

- The school deadline list exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the school deadline list were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final school deadline list are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether free and paid tiers differ in schedule precision or concurrency is NOT VERIFIED; the 15 running-task cap is documented.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
