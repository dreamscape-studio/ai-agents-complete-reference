---
name: standing-rules-maintenance
description: "Standing Rules Maintenance skill."
---

# Poke — Standing Rules Maintenance

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Keep standing rules short, current, and repeated back after every change.

## When to use it

Use this skill when: keep standing rules short, current, and repeated back after every change.

## Inputs to give Poke

Approval gates, ceilings, quiet hours, never-list

## Method

1. Change one rule at a time.
2. Ask for full readback after changes.
3. Date each version in your own notes.
4. Delete rules that no longer apply.

## Guardrail

Rule lists that only grow become unreadable and unenforced.

## Done when

Rules Poke can actually follow.

## Copy-ready starter

```text
Help me with: standing rules maintenance. Inputs: Approval gates, ceilings, quiet hours, never-list. Ask me before spending, sending, or booking anything. Report back with: rules Poke can actually follow.
```

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Keep standing rules short, current, and repeated back after every change.

- **Input — Approval gates:** explicit yes on the exact item and amount; silence does not count.
- **Input — Ceilings:** $300 for the month across plan, credits, top-ups and purchases.
- **Input — Quiet hours:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.
- **Input — Never-list:** the current list of 42 items, frozen at the start of the run.

Run: Poke works the method in order — change one rule at a time; then ask for full readback after changes; then date each version in your own notes. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): rules Poke can actually follow. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: rule lists that only grow become unreadable and unenforced. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Ask for full readback after changes" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of standing rules maintenance.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; in standing rules maintenance specifically, compare the result with the evidence expected (rules Poke can actually follow) and treat any mismatch as this failure.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; in standing rules maintenance specifically, compare the result with the evidence expected (rules Poke can actually follow) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: rules Poke can actually follow.
- [ ] Inputs actually used were the ones named (Approval gates; ceilings; quiet hours) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for standing rules maintenance, against approval gates).
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for standing rules maintenance, against approval gates).
- [ ] Boundary held: rule lists that only grow become unreadable and unenforced.
- [ ] Uncertain, skipped or guessed items in standing rules maintenance are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Declines and reschedules carry an alternative or a clear no — never a silent disappearance — in standing rules maintenance this protects rules Poke can actually follow.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for standing rules maintenance: rule lists that only grow become unreadable and unenforced.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents messaging-native delegation with inbox/calendar watching and proactive messages; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
