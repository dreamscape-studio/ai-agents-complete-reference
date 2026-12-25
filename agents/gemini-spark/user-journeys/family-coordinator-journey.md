# Family coordinator journey — Gemini Spark

[Gemini Spark reference](../README.md) | [user journeys index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

A coordinator merges calendars, lists, and school mail into one weekly plan.

## Inputs

- family calendars
- lists

## Steps

1. Start from the trigger in the person's day, not from the product's home screen.
2. List what they must prepare, approve, and check, in the order they meet it.
3. Design the unhappy path: missing input, declined consent, failed run, wrong output.
4. Measure the journey in minutes of human attention, not agent runtime.
5. Write the one-paragraph version a new user could follow without help.

## Journey map

| Stage | Person does | Agent does | Gate or risk |
|---|---|---|---|
| Trigger |  |  |  |
| Prepare |  |  | Scope and permissions |
| Delegate |  |  | Instruction quality |
| Decide |  |  | Approval gate |
| File and exit |  |  | Evidence and undo path |

## Approval gate

Confirm date, time zone, attendees, and location before the event is created, moved, or cancelled. A schedule will not run while 15 tasks are already running, so check capacity for time-critical work.

## Evidence of completion

- The coordinator journey map exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the coordinator journey map were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final coordinator journey map are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether free and paid tiers differ in schedule precision or concurrency is NOT VERIFIED; the 15 running-task cap is documented.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
