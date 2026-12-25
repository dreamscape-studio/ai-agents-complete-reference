---
name: post-travel-schedule-recovery
description: "Post Travel Schedule Recovery skill."
---

# Post-Travel Schedule Recovery

[Rene overview](../../README.md) | [Skills](../README.md)

Lighten the first day back from travel in general scheduling terms: late start, no stacked meetings, admin batched, without medical claims.

This uses Rene's documented surface: connected calendar, chosen Apple Health categories, and email, notes, reminders, travel changes, and follow-ups per its FAQ.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Lighten the first day back from travel in general scheduling terms: late start, no stacked meetings, admin batched, without medical claims. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Travel:** new arrival or departure time, items anchored to the old time, people affected by the change.

## Workflow

1. Freeze the old plan and mark every anchored item
2. Cascade the change through reminders and follow-ups
3. Apply the move/drop/shorten priority order
4. Show the diff and wait for approval before anyone is told

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Updating the calendar entry but not the reminders and messages that depended on it.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

A before/after diff listing every moved, dropped, or shortened item. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Post-Travel Schedule Recovery: Lighten the first day back from travel in general scheduling terms: late start, no stacked meetings, admin batched, without medical claims. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a two-leg trip where the return lands late on a Sunday and Monday morning is already booked solid. The job: Lighten the first day back from travel in general scheduling terms: late start, no stacked meetings, admin batched, without medical claims.

- **Input — New arrival or departure time:** the current, dated version from Marina Dental, not last month's copy.
- **Input — Items anchored to the old time:** the narrow version covering Omar Haddad's items only, widened later if it works.
- **Input — People affected by the change:** Sam Okafor at Helios Labs, reached through the address/number already on file.

Run: Rene works the method in order — freeze the old plan and mark every anchored item; then cascade the change through reminders and follow-ups; then apply the move/drop/shorten priority order. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a before/after diff listing every moved, dropped, or shortened item. In this scenario that arrives as a one-page trip sheet: legs, confirmations, and what changed since booking, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Freeze the old plan and mark every anchored item" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of post-travel schedule recovery.
- **Failure:** Updating the calendar entry but not the reminders and messages that depended on it. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for post-travel schedule recovery, against new arrival or departure time.
- **Failure:** A plan assumes a connection, check-in window or transfer that the actual booking does not allow. **Recovery:** rebuild the timeline from the confirmation documents, not from the summary, and flag any gap under the safe minimum; in post-travel schedule recovery specifically, compare the result with the evidence expected (a before/after diff listing every moved, dropped, or shortened item) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: a before/after diff listing every moved, dropped, or shortened item.
- [ ] Inputs actually used were the ones named (new arrival or departure time; items anchored to the old time; people affected by the change) — nothing extra was pulled in.
- [ ] Confirm cancellation/change terms for anything prepaid, in writing, before the trip starts (for post-travel schedule recovery, against new arrival or departure time).
- [ ] Check that every anchored item (ride, hotel, meeting) still fits the final arrival/departure times (for post-travel schedule recovery, against new arrival or departure time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in post-travel schedule recovery are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown — in post-travel schedule recovery this protects a before/after diff listing every moved, dropped, or shortened item.
- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow.
- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you.
- Skill-specific boundary for post-travel schedule recovery: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents Apple Health categories you choose to share (sleep, steps, workouts, heart rate); [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
