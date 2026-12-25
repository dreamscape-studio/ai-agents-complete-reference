---
name: buffer-time-planning
description: "Buffer Time Planning skill."
---

# Poke — Buffer Time Planning

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Insert realistic buffers around events that involve travel, prep, or emotional recovery.

## When to use it

Use this skill when: insert realistic buffers around events that involve travel, prep, or emotional recovery.

## Inputs to give Poke

Event types needing buffers, buffer lengths

## Method

1. Tag event types: travel, prep-heavy, draining.
2. Set default buffer per type.
3. Ask Poke to flag back-to-back violations.
4. Protect buffers from invite creep.

## Guardrail

Buffers you always surrender are not buffers.

## Done when

Days that are physically possible.

## Copy-ready starter

```text
Help me with: buffer time planning. Inputs: Event types needing buffers, buffer lengths. Ask me before spending, sending, or booking anything. Report back with: days that are physically possible.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Insert realistic buffers around events that involve travel, prep, or emotional recovery.

- **Input — Event types needing buffers:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.
- **Input — Buffer lengths:** no interruptions 09:00–11:00; 30-minute buffers around external meetings (for buffer lengths specifically, re-checked at run time).

Run: Poke works the method in order — tag event types: travel, prep-heavy, draining; then set default buffer per type; then ask Poke to flag back-to-back violations. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): days that are physically possible. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: buffers you always surrender are not buffers. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; in buffer time planning specifically, compare the result with the evidence expected (days that are physically possible) and treat any mismatch as this failure.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; for buffer time planning, re-check event types needing buffers against the source before re-running.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; for buffer time planning, re-check event types needing buffers against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: days that are physically possible.
- [ ] Inputs actually used were the ones named (Event types needing buffers; buffer lengths) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for buffer time planning, against event types needing buffers).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for buffer time planning, against event types needing buffers).
- [ ] Boundary held: buffers you always surrender are not buffers.
- [ ] Uncertain, skipped or guessed items in buffer time planning are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Declines and reschedules carry an alternative or a clear no — never a silent disappearance — in buffer time planning this protects days that are physically possible.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for buffer time planning: buffers you always surrender are not buffers.

## Capability grounding and NOT VERIFIED

This skill relies on messaging-native delegation with inbox/calendar watching and proactive messages, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
