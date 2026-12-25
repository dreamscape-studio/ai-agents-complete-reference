---
name: reminder-escalation-design
description: "Reminder Escalation Design skill."
---

# Reminder Escalation Design

[Rene overview](../../README.md) | [Skills](../README.md)

Design reminder chains that escalate in clarity, not volume: one nudge, one deadline warning, then silence or a single summary.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

## When to use it

Use this for the following job: Design reminder chains that escalate in clarity, not volume: one nudge, one deadline warning, then silence or a single summary. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Reminder:** trigger time, wording that prompts action, escalation and stop.
- **Deadline:** hard deadline, milestones, buffer and checkpoint.

## Workflow

1. Tie the reminder to preparation or departure, not the event start
2. Write wording that names the next physical action
3. Cap the chain at two nudges plus a summary
4. Stop the chain the moment the task is done or dropped
5. Plan backwards from the deadline with buffer days
6. Set a slippage checkpoint well before the end
7. Report slippage at the checkpoint with options
8. Protect the final buffer from new commitments

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Reminder chains that nag identically until they are muted and then missed when it matters.
- Plans with no checkpoint, so slippage is discovered when only panic remains.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The chain timings, wording, and stop condition. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Reminder Escalation Design: Design reminder chains that escalate in clarity, not volume: one nudge, one deadline warning, then silence or a single summary. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Design reminder chains that escalate in clarity, not volume: one nudge, one deadline warning, then silence or a single summary.

- **Input — Trigger time:** weekdays at 08:30, silent at weekends.
- **Input — Wording that prompts action:** alert only, no draft or booking, until the first week proves precision.
- **Input — Escalation and stop:** the narrow version covering Omar Haddad's items only, widened later if it works.
- **Input — Hard deadline:** Friday 17:00 Europe/London, hard cutoff.

Run: Rene works the method in order — tie the reminder to preparation or departure, not the event start; then write wording that names the next physical action; then cap the chain at two nudges plus a summary. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the chain timings, wording, and stop condition. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Tie the reminder to preparation or departure, not the event start" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of reminder escalation design.
- **Failure:** Reminder chains that nag identically until they are muted and then missed when it matters. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for reminder escalation design, against trigger time.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; for reminder escalation design, re-check trigger time against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: the chain timings, wording, and stop condition.
- [ ] Inputs actually used were the ones named (trigger time; wording that prompts action; escalation and stop) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for reminder escalation design, against trigger time).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for reminder escalation design, against trigger time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in reminder escalation design are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict — in reminder escalation design this protects the chain timings, wording, and stop condition.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Skill-specific boundary for reminder escalation design: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents email, calendar, notes, reminders, work apps, travel changes and follow-ups per the FAQ; [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
