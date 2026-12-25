# Cognitive load schedule design — Gemini Spark

[Gemini Spark reference](../README.md) | [accessibility index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Design schedules and reminders that batch decisions and avoid reminder storms.

## Inputs

- reminder list
- daily rhythm

## Steps

1. Name the access need precisely (vision, hearing, motor, cognitive, language) and the low-load schedule design it affects.
2. Test with the actual assistive setup the person uses, not a simulation of it.
3. Fix the instruction or format so the low-load schedule design arrives accessible by default, not on request.
4. Check the failure path too: error messages, confirmations, and approvals must be reachable.
5. Record what works, what does not, and the workaround, where the next person will find it.

## Access check

| Need | Tested with | Works? | Workaround |
|---|---|---|---|
| Vision (screen reader, magnification) |  |  |  |
| Hearing (captions, transcripts) |  |  |  |
| Motor (keyboard, voice, switch) |  |  |  |
| Cognitive (plain language, pacing) |  |  |  |

## Approval gate

Confirm date, time zone, attendees, and location before the event is created, moved, or cancelled. A schedule will not run while 15 tasks are already running, so check capacity for time-critical work.

## Evidence of completion

- The low-load schedule design exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the low-load schedule design were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final low-load schedule design are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether free and paid tiers differ in schedule precision or concurrency is NOT VERIFIED; the 15 running-task cap is documented.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
