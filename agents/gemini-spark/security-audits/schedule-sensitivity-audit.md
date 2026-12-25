# Schedule sensitivity audit — Gemini Spark

[Gemini Spark reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

List schedules that run while you are offline and remove sensitive actions from unattended runs.

## Inputs

- schedule list
- sensitivity ratings

## Steps

1. Freeze changes during the audit or log them, or the schedule sensitivity audit describes a moving target.
2. Sample real artefacts (shares, approvals, exports) rather than trusting settings pages.
3. Separate configuration risk from product limits; they need different responses.
4. Write findings so a non-specialist owner can act on them without translation.
5. Set the next audit date now, while the findings are still uncomfortable.

## Findings register

| Finding | Blast radius | Owner | Fix by | Verified fixed |
|---|---|---|---|---|
|  |  |  |  | Re-test, not screenshot |
|  |  |  |  |  |
|  |  |  |  |  |

## Approval gate

Confirm date, time zone, attendees, and location before the event is created, moved, or cancelled. A schedule will not run while 15 tasks are already running, so check capacity for time-critical work.

## Evidence of completion

- The schedule sensitivity audit exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the schedule sensitivity audit were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final schedule sensitivity audit are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether free and paid tiers differ in schedule precision or concurrency is NOT VERIFIED; the 15 running-task cap is documented.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
