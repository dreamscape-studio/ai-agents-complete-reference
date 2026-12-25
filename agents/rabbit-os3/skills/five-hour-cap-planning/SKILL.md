---
name: rabbit-os3-five-hour-cap-planning
description: Five hour cap planning for rabbit OS3 — use when short-term limits interrupt long sessions.
---

# rabbit OS3 skill — Five hour cap planning

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when short-term limits interrupt long sessions.

## Procedure

1. Split marathon tasks into resumable stages
2. Save state before each stage
3. Schedule stages across cap windows

## Boundary

A cap pause must never leave a half-sent message or half-paid order.

## Evidence of done

Stage plan with saved state and safe pause points.

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Short-term limits interrupt long sessions.

- **Input — Connected computer for five hour cap planning:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Split marathon tasks into resumable stages" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — split marathon tasks into resumable stages; then save state before each stage; then schedule stages across cap windows.

Output (evidence of done): stage plan with saved state and safe pause points. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: a cap pause must never leave a half-sent message or half-paid order. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Schedule stages across cap windows" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of five hour cap planning.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; in five hour cap planning specifically, compare the result with the evidence expected (stage plan with saved state and safe pause points) and treat any mismatch as this failure.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; for five hour cap planning, re-check connected computer for five hour cap planning against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: stage plan with saved state and safe pause points.
- [ ] Inputs actually used were the ones named (connected computer for five hour cap planning; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for five hour cap planning, against connected computer for five hour cap planning).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for five hour cap planning, against connected computer for five hour cap planning).
- [ ] Boundary held: a cap pause must never leave a half-sent message or half-paid order.
- [ ] Uncertain, skipped or guessed items in five hour cap planning are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in five hour cap planning this protects stage plan with saved state and safe pause points.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Skill-specific boundary for five hour cap planning: a cap pause must never leave a half-sent message or half-paid order.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents plan usage bounded by weekly and five-hour caps as reported in this reference, with no published task-equivalent allowance; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: money ceilings — plan price, credits and usage count toward one ceiling you set, and usage caps are opaque. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: terms were reported in Sep 2026 as technical preview/beta, not for production/regulated/safety-critical use; current status is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
