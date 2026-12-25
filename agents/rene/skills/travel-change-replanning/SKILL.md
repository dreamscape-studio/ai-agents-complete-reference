---
name: travel-change-replanning
description: "Travel Change Replanning skill."
---

# Travel Change Replanning

[Rene overview](../../README.md) | [Skills](../README.md)

Rebuild the day when a train, flight, or appointment moves: cascade the change through reminders, follow-ups, and rest windows, then show the diff for approval.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Rebuild the day when a train, flight, or appointment moves: cascade the change through reminders, follow-ups, and rest windows, then show the diff for approval. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Travel:** new arrival or departure time, items anchored to the old time, people affected by the change.
- **Follow-Up:** who owes what, when it was promised, tone and stop rule.

## Workflow

1. Freeze the old plan and mark every anchored item
2. Cascade the change through reminders and follow-ups
3. Apply the move/drop/shorten priority order
4. Show the diff and wait for approval before anyone is told
5. State the outstanding item in one sentence
6. Draft the chase with a specific, easy next step
7. Set the stop rule: reply, refusal, or second chase
8. Hold every draft for approval before sending

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Updating the calendar entry but not the reminders and messages that depended on it.
- Chasing on a schedule after the other side has already replied in another thread.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

A before/after diff listing every moved, dropped, or shortened item. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Travel Change Replanning: Rebuild the day when a train, flight, or appointment moves: cascade the change through reminders, follow-ups, and rest windows, then show the diff for approval. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a family visit booked around a fixed event, with one traveller arriving a day after the others. The job: Rebuild the day when a train, flight, or appointment moves: cascade the change through reminders, follow-ups, and rest windows, then show the diff for approval.

- **Input — New arrival or departure time:** the current, dated version from Kite Logistics, not last month's copy.
- **Input — Items anchored to the old time:** the current, dated version from Marina Dental, not last month's copy.
- **Input — People affected by the change:** Maya Chen at Fernwood Clinic, reached through the address/number already on file.
- **Input — Who owes what:** as written in the brief, with anything missing flagged rather than assumed.

Run: Rene works the method in order — freeze the old plan and mark every anchored item; then cascade the change through reminders and follow-ups; then apply the move/drop/shorten priority order. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): a before/after diff listing every moved, dropped, or shortened item. In this scenario that arrives as a one-page trip sheet: legs, confirmations, and what changed since booking, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Freeze the old plan and mark every anchored item" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of travel change replanning.
- **Failure:** Updating the calendar entry but not the reminders and messages that depended on it. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for travel change replanning, against new arrival or departure time.
- **Failure:** A plan assumes a connection, check-in window or transfer that the actual booking does not allow. **Recovery:** rebuild the timeline from the confirmation documents, not from the summary, and flag any gap under the safe minimum; here that means pausing travel change replanning and confirming new arrival or departure time with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: a before/after diff listing every moved, dropped, or shortened item.
- [ ] Inputs actually used were the ones named (new arrival or departure time; items anchored to the old time; people affected by the change) — nothing extra was pulled in.
- [ ] Confirm cancellation/change terms for anything prepaid, in writing, before the trip starts (for travel change replanning, against new arrival or departure time).
- [ ] Open each confirmation yourself and match date, time, timezone and name spelling against the plan (for travel change replanning, against new arrival or departure time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in travel change replanning are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown — in travel change replanning this protects a before/after diff listing every moved, dropped, or shortened item.
- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you.
- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow.
- Skill-specific boundary for travel change replanning: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: calendar availability checks and adding agreed plans (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
