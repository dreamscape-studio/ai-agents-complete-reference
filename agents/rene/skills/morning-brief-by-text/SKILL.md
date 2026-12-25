---
name: morning-brief-by-text
description: "Morning Brief By Text skill."
---

# Morning Brief by Text

[Rene overview](../../README.md) | [Skills](../README.md)

Compose a morning brief that fits one screen: first commitment, travel or prep needed, one health-aware scheduling note, and decisions due today.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Compose a morning brief that fits one screen: first commitment, travel or prep needed, one health-aware scheduling note, and decisions due today. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Travel:** new arrival or departure time, items anchored to the old time, people affected by the change.
- **Health:** categories shared, purpose per category, review date.

## Workflow

1. Freeze the old plan and mark every anchored item
2. Cascade the change through reminders and follow-ups
3. Apply the move/drop/shorten priority order
4. Show the diff and wait for approval before anyone is told
5. Share the minimum categories for the stated purpose
6. Record purpose and review date per category
7. Use scheduling conclusions, not raw detail, in messages
8. Revoke categories that stop earning their place

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Updating the calendar entry but not the reminders and messages that depended on it.
- Sharing every category because setup offered it, long after the purpose changed.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

A before/after diff listing every moved, dropped, or shortened item. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Morning Brief by Text: Compose a morning brief that fits one screen: first commitment, travel or prep needed, one health-aware scheduling note, and decisions due today. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a two-leg trip where the return lands late on a Sunday and Monday morning is already booked solid. The job: Compose a morning brief that fits one screen: first commitment, travel or prep needed, one health-aware scheduling note, and decisions due today.

- **Input — New arrival or departure time:** the narrow version covering Priya Nair's items only, widened later if it works.
- **Input — Items anchored to the old time:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — People affected by the change:** Priya Nair at Helios Labs, reached through the address/number already on file.
- **Input — Categories shared:** as written in the brief, with anything missing flagged rather than assumed (for categories shared specifically, re-checked at run time).

Run: Rene works the method in order — freeze the old plan and mark every anchored item; then cascade the change through reminders and follow-ups; then apply the move/drop/shorten priority order. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): a before/after diff listing every moved, dropped, or shortened item. In this scenario that arrives as a one-page trip sheet: legs, confirmations, and what changed since booking, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Freeze the old plan and mark every anchored item" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of morning brief by text.
- **Failure:** Updating the calendar entry but not the reminders and messages that depended on it. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for morning brief by text, against new arrival or departure time.
- **Failure:** A change to one leg silently invalidates the hotel, ride or meeting anchored to the old time. **Recovery:** list everything anchored to the changed time and re-confirm each anchor explicitly; for morning brief by text, re-check new arrival or departure time against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: a before/after diff listing every moved, dropped, or shortened item.
- [ ] Inputs actually used were the ones named (new arrival or departure time; items anchored to the old time; people affected by the change) — nothing extra was pulled in.
- [ ] Check that every anchored item (ride, hotel, meeting) still fits the final arrival/departure times (for morning brief by text, against new arrival or departure time).
- [ ] Confirm cancellation/change terms for anything prepaid, in writing, before the trip starts (for morning brief by text, against new arrival or departure time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in morning brief by text are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you — in morning brief by text this protects a before/after diff listing every moved, dropped, or shortened item.
- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown.
- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow.
- Skill-specific boundary for morning brief by text: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: Apple Health categories you choose to share (sleep, steps, workouts, heart rate) (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
