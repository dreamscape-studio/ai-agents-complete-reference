---
name: calendar-conflict-watch
description: "Calendar Conflict Watch skill."
---

# Poke — Calendar Conflict Watch

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Watch for double-bookings and impossible travel gaps before the day arrives.

## When to use it

Use this skill when: watch for double-bookings and impossible travel gaps before the day arrives.

## Inputs to give Poke

Calendars connected, minimum gap, travel assumptions

## Method

1. Connect calendars read-first where possible.
2. Define your minimum buffer between places.
3. Ask for conflicts a week ahead, not same-day.
4. Decide yourself which event moves.

## Guardrail

Poke can spot overlap; only you know which meeting is expendable.

## Done when

Conflicts surfaced while rescheduling is still polite.

## Copy-ready starter

```text
Help me with: calendar conflict watch. Inputs: Calendars connected, minimum gap, travel assumptions. Ask me before spending, sending, or booking anything. Report back with: conflicts surfaced while rescheduling is still polite.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Watch for double-bookings and impossible travel gaps before the day arrives.

- **Input — Calendars connected:** the work calendar plus the family calendar, conflicts reported not auto-resolved.
- **Input — Minimum gap:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.
- **Input — Travel assumptions:** out Friday 09:40, back Sunday 21:15, one checked bag.

Run: Poke works the method in order — connect calendars read-first where possible; then define your minimum buffer between places; then ask for conflicts a week ahead, not same-day. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): conflicts surfaced while rescheduling is still polite. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: poke can spot overlap; only you know which meeting is expendable. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Connect calendars read-first where possible" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of calendar conflict watch.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; for calendar conflict watch, re-check calendars connected against the source before re-running.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; for calendar conflict watch, re-check calendars connected against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: conflicts surfaced while rescheduling is still polite.
- [ ] Inputs actually used were the ones named (Calendars connected; minimum gap; travel assumptions) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for calendar conflict watch, against calendars connected).
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for calendar conflict watch, against calendars connected).
- [ ] Boundary held: poke can spot overlap; only you know which meeting is expendable.
- [ ] Uncertain, skipped or guessed items in calendar conflict watch are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in calendar conflict watch this protects conflicts surfaced while rescheduling is still polite.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for calendar conflict watch: poke can spot overlap; only you know which meeting is expendable.

## Capability grounding and NOT VERIFIED

This skill relies on reminders and scheduled/background automations (Recipes), as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
