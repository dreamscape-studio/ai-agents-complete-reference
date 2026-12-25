---
name: appointment-preparation
description: "Appointment Preparation skill."
---

# Appointment Preparation

[Rene overview](../../README.md) | [Skills](../README.md)

Prepare for an appointment with documents to bring, questions to ask, travel buffer, and a reminder chain that ends at departure, not at start time.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

## When to use it

Use this for the following job: Prepare for an appointment with documents to bring, questions to ask, travel buffer, and a reminder chain that ends at departure, not at start time. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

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
Appointment Preparation: Prepare for an appointment with documents to bring, questions to ask, travel buffer, and a reminder chain that ends at departure, not at start time. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Prepare for an appointment with documents to bring, questions to ask, travel buffer, and a reminder chain that ends at departure, not at start time.

- **Input — New arrival or departure time:** the current, dated version from Helios Labs, not last month's copy.
- **Input — Items anchored to the old time:** the current, dated version from Fernwood Clinic, not last month's copy.
- **Input — People affected by the change:** Sam Okafor at Fernwood Clinic, reached through the address/number already on file.
- **Input — Trigger time:** every Monday 09:00, plus a manual run on request.

Run: Rene works the method in order — freeze the old plan and mark every anchored item; then cascade the change through reminders and follow-ups; then apply the move/drop/shorten priority order. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): a before/after diff listing every moved, dropped, or shortened item. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Freeze the old plan and mark every anchored item" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of appointment preparation.
- **Failure:** Updating the calendar entry but not the reminders and messages that depended on it. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for appointment preparation, against new arrival or departure time.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; for appointment preparation, re-check new arrival or departure time against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: a before/after diff listing every moved, dropped, or shortened item.
- [ ] Inputs actually used were the ones named (new arrival or departure time; items anchored to the old time; people affected by the change) — nothing extra was pulled in.
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for appointment preparation, against new arrival or departure time).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for appointment preparation, against new arrival or departure time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in appointment preparation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict — in appointment preparation this protects a before/after diff listing every moved, dropped, or shortened item.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for appointment preparation: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: calendar availability checks and adding agreed plans (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: paid pricing, free limits, credits and entitlements are not clearly published on the official website. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
