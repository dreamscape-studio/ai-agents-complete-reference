---
name: timezone-shift-planning
description: "Timezone Shift Planning skill."
---

# Timezone Shift Planning

[Rene overview](../../README.md) | [Skills](../README.md)

Re-express a schedule across timezones for travel, keeping sleep and meeting times unambiguous with explicit zone labels on every item.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Re-express a schedule across timezones for travel, keeping sleep and meeting times unambiguous with explicit zone labels on every item. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Sleep:** target wake time, latest acceptable wind-down start, which evenings are exceptions.
- **Travel:** new arrival or departure time, items anchored to the old time, people affected by the change.

## Workflow

1. Work backwards from the wake time to a wind-down start
2. List evening items that cross that line
3. Move, shorten, or explicitly accept each crossing
4. Confirm the final evening shape before reminders are set
5. Freeze the old plan and mark every anchored item
6. Cascade the change through reminders and follow-ups
7. Apply the move/drop/shorten priority order
8. Show the diff and wait for approval before anyone is told

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Treating the sleep window as elastic whenever the evening gets busy; decide exceptions in advance, not at 23:30.
- Updating the calendar entry but not the reminders and messages that depended on it.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The agreed wind-down start and the list of items moved to protect it. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Timezone Shift Planning: Re-express a schedule across timezones for travel, keeping sleep and meeting times unambiguous with explicit zone labels on every item. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a family visit booked around a fixed event, with one traveller arriving a day after the others. The job: Re-express a schedule across timezones for travel, keeping sleep and meeting times unambiguous with explicit zone labels on every item.

- **Input — Target wake time:** 06:45, including weekends unless an exception is named.
- **Input — Latest acceptable wind-down start:** 22:30 at the latest; screens and work stop then.
- **Input — Which evenings are exceptions:** Friday evening only; every other evening keeps the window.
- **Input — New arrival or departure time:** the current, dated version from Alder & Co., not last month's copy.

Run: Rene works the method in order — work backwards from the wake time to a wind-down start; then list evening items that cross that line; then move, shorten, or explicitly accept each crossing. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the agreed wind-down start and the list of items moved to protect it. In this scenario that arrives as a one-page trip sheet: legs, confirmations, and what changed since booking, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Confirm the final evening shape before reminders are set" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of timezone shift planning.
- **Failure:** Treating the sleep window as elastic whenever the evening gets busy; decide exceptions in advance, not at 23:30. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for timezone shift planning, against target wake time.
- **Failure:** A change to one leg silently invalidates the hotel, ride or meeting anchored to the old time. **Recovery:** list everything anchored to the changed time and re-confirm each anchor explicitly; in timezone shift planning specifically, compare the result with the evidence expected (the agreed wind-down start and the list of items moved to protect it) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the agreed wind-down start and the list of items moved to protect it.
- [ ] Inputs actually used were the ones named (target wake time; latest acceptable wind-down start; which evenings are exceptions) — nothing extra was pulled in.
- [ ] Open each confirmation yourself and match date, time, timezone and name spelling against the plan (for timezone shift planning, against target wake time).
- [ ] Confirm cancellation/change terms for anything prepaid, in writing, before the trip starts (for timezone shift planning, against target wake time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in timezone shift planning are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown — in timezone shift planning this protects the agreed wind-down start and the list of items moved to protect it.
- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you.
- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow.
- Skill-specific boundary for timezone shift planning: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: Apple Health categories you choose to share (sleep, steps, workouts, heart rate) (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
