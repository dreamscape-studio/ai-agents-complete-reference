# Family conflict finder — Gemini Spark

[Gemini Spark reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Ask where family calendars conflict this week and what each conflict costs to move.

## Copy-ready prompt

> Ask where family calendars conflict this week and what each conflict costs to move.

## Inputs

- family calendars
- week window

## Steps

1. Check the scope line first: whose data, what date window, which audience.
2. Ask for the conflict report in the stated structure so gaps are visible, not smoothed over.
3. Challenge one claim at random against its source; if it fails, re-ask with tighter bounds.
4. Keep anything external behind the approval gate below, however good the draft reads.
5. Note the cost or usage of the ask if your plan meters it.

## Approval gate

Confirm date, time zone, attendees, and location before the event is created, moved, or cancelled. A schedule will not run while 15 tasks are already running, so check capacity for time-critical work.

## Evidence of completion

- The conflict report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the conflict report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final conflict report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether free and paid tiers differ in schedule precision or concurrency is NOT VERIFIED; the 15 running-task cap is documented.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
