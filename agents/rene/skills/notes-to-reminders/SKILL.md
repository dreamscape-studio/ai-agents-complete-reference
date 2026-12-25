---
name: notes-to-reminders
description: "Notes To Reminders skill."
---

# Notes to Reminders

[Rene overview](../../README.md) | [Skills](../README.md)

Convert scattered notes into dated reminders only where the note contains a real commitment, leaving observations as notes.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

## When to use it

Use this for the following job: Convert scattered notes into dated reminders only where the note contains a real commitment, leaving observations as notes. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Reminder:** trigger time, wording that prompts action, escalation and stop.

## Workflow

1. Tie the reminder to preparation or departure, not the event start
2. Write wording that names the next physical action
3. Cap the chain at two nudges plus a summary
4. Stop the chain the moment the task is done or dropped

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Reminder chains that nag identically until they are muted and then missed when it matters.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The chain timings, wording, and stop condition. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Notes to Reminders: Convert scattered notes into dated reminders only where the note contains a real commitment, leaving observations as notes. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Convert scattered notes into dated reminders only where the note contains a real commitment, leaving observations as notes.

- **Input — Trigger time:** the next 14 days only, then review.
- **Input — Wording that prompts action:** alert only, no draft or booking, until the first week proves precision.
- **Input — Escalation and stop:** the current, dated version from Northwind Studio, not last month's copy.

Run: Rene works the method in order — tie the reminder to preparation or departure, not the event start; then write wording that names the next physical action; then cap the chain at two nudges plus a summary. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): the chain timings, wording, and stop condition. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Tie the reminder to preparation or departure, not the event start" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of notes to reminders.
- **Failure:** Reminder chains that nag identically until they are muted and then missed when it matters. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for notes to reminders, against trigger time.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; in notes to reminders specifically, compare the result with the evidence expected (the chain timings, wording, and stop condition) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the chain timings, wording, and stop condition.
- [ ] Inputs actually used were the ones named (trigger time; wording that prompts action; escalation and stop) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for notes to reminders, against trigger time).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for notes to reminders, against trigger time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in notes to reminders are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in notes to reminders this protects the chain timings, wording, and stop condition.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for notes to reminders: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: email, calendar, notes, reminders, work apps, travel changes and follow-ups per the FAQ (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: paid pricing, free limits, credits and entitlements are not clearly published on the official website. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
