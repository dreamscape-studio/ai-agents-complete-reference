---
name: travel-packing-reminders
description: "Travel Packing Reminders skill."
---

# Travel Packing Reminder Plan

[Rene overview](../../README.md) | [Skills](../README.md)

Build a packing reminder sequence tied to departure time and trip type, split into buy, pack, and carry-on essentials.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

## When to use it

Use this for the following job: Build a packing reminder sequence tied to departure time and trip type, split into buy, pack, and carry-on essentials. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Travel:** new arrival or departure time, items anchored to the old time, people affected by the change.
- **Reminder:** trigger time, wording that prompts action, escalation and stop.

## Workflow

1. Freeze the old plan and mark every anchored item
2. Cascade the change through reminders and follow-ups
3. Apply the move/drop/shorten priority order
4. Show the diff and wait for approval before anyone is told
5. Tie the reminder to preparation or departure, not the event start
6. Write wording that names the next physical action
7. Cap the chain at two nudges plus a summary
8. Stop the chain the moment the task is done or dropped

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Updating the calendar entry but not the reminders and messages that depended on it.
- Reminder chains that nag identically until they are muted and then missed when it matters.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

A before/after diff listing every moved, dropped, or shortened item. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Travel Packing Reminder Plan: Build a packing reminder sequence tied to departure time and trip type, split into buy, pack, and carry-on essentials. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a two-leg trip where the return lands late on a Sunday and Monday morning is already booked solid. The job: Build a packing reminder sequence tied to departure time and trip type, split into buy, pack, and carry-on essentials.

- **Input — New arrival or departure time:** the narrow version covering Sam Okafor's items only, widened later if it works.
- **Input — Items anchored to the old time:** the narrow version covering Lena Fischer's items only, widened later if it works.
- **Input — People affected by the change:** Maya Chen at Northwind Studio, reached through the address/number already on file.
- **Input — Trigger time:** weekdays at 08:30, silent at weekends.

Run: Rene works the method in order — freeze the old plan and mark every anchored item; then cascade the change through reminders and follow-ups; then apply the move/drop/shorten priority order. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): a before/after diff listing every moved, dropped, or shortened item. In this scenario that arrives as a dated timeline with every time's timezone named and anchors re-confirmed, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Freeze the old plan and mark every anchored item" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of travel packing reminder plan.
- **Failure:** Updating the calendar entry but not the reminders and messages that depended on it. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for travel packing reminder plan, against new arrival or departure time.
- **Failure:** A change to one leg silently invalidates the hotel, ride or meeting anchored to the old time. **Recovery:** list everything anchored to the changed time and re-confirm each anchor explicitly; for travel packing reminder plan, re-check new arrival or departure time against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: a before/after diff listing every moved, dropped, or shortened item.
- [ ] Inputs actually used were the ones named (new arrival or departure time; items anchored to the old time; people affected by the change) — nothing extra was pulled in.
- [ ] Open each confirmation yourself and match date, time, timezone and name spelling against the plan (for travel packing reminder plan, against new arrival or departure time).
- [ ] Confirm cancellation/change terms for anything prepaid, in writing, before the trip starts (for travel packing reminder plan, against new arrival or departure time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in travel packing reminder plan are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow — in travel packing reminder plan this protects a before/after diff listing every moved, dropped, or shortened item.
- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you.
- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown.
- Skill-specific boundary for travel packing reminder plan: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents email, calendar, notes, reminders, work apps, travel changes and follow-ups per the FAQ; [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
