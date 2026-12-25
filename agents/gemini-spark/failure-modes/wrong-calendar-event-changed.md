# Wrong calendar event changed — Gemini Spark

[Gemini Spark reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Task reschedules the wrong event with a similar name; restore it and tighten naming rules.

## Inputs

- event list
- change history

## Steps

1. Assume it will happen again and design the recovery path for the wrong event recovery record first.
2. Check what the agent believed at the time: sources, scope, and approvals it used.
3. Fix the instruction or scope, then re-run the failing case plus two neighbours.
4. Tell affected people what was wrong and what changed; silent fixes erode trust.
5. Log it with date, impact, and fix so patterns across failures become visible.

## Incident record

| Field | Entry |
|---|---|
| First noticed (date, by whom) |  |
| Trigger and scope |  |
| Who received or acted on faulty output |  |
| Containment taken |  |
| Root cause layer | Input / instruction / product limit / connection |
| Guardrail added |  |
| Added to evaluation set | Yes / no, with case reference |

## Approval gate

Confirm date, time zone, attendees, and location before the event is created, moved, or cancelled. A schedule will not run while 15 tasks are already running, so check capacity for time-critical work.

## Evidence of completion

- The wrong event recovery record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the wrong event recovery record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final wrong event recovery record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether free and paid tiers differ in schedule precision or concurrency is NOT VERIFIED; the 15 running-task cap is documented.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
