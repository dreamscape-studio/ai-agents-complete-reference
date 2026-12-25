# Schedule did not run diagnosis — Gemini Spark

[Gemini Spark reference](../README.md) | [troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

A schedule missed its run; check the fifteen-task cap, trigger, and offline sensitivity rules.

## Inputs

- schedule details
- run history

## Steps

1. Stop any automation that is actively making it worse before diagnosing.
2. Compare a working case with the failing one; the diff is usually the answer.
3. Read the agent's stated sources and steps; wrong inputs explain most wrong outputs.
4. Escalate to official support with timestamps and artefacts, not adjectives.
5. Add a guardrail or checklist item so this failure gets caught earlier next time.

## Approval gate

Confirm date, time zone, attendees, and location before the event is created, moved, or cancelled. A schedule will not run while 15 tasks are already running, so check capacity for time-critical work.

## Evidence of completion

- The missed schedule diagnosis exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the missed schedule diagnosis were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final missed schedule diagnosis are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether free and paid tiers differ in schedule precision or concurrency is NOT VERIFIED; the 15 running-task cap is documented.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
