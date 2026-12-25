# Habit Cue Scheduling

[Rene overview](../../README.md) | [Skills](../README.md)

Attach a small general-wellness habit to an existing daily cue (after breakfast, after the commute) and track completion without streak-shaming.

This uses Rene's documented surface: connected calendar, chosen Apple Health categories, and email, notes, reminders, travel changes, and follow-ups per its FAQ.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Attach a small general-wellness habit to an existing daily cue (after breakfast, after the commute) and track completion without streak-shaming. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Calendar:** date window, timezone, minimum gap and buffers.
- **Reminder:** trigger time, wording that prompts action, escalation and stop.

## Workflow

1. Read availability with buffers applied, not raw gaps
2. Label every time with its timezone
3. Flag tentative and recurring items separately
4. Offer concrete slots rather than open-ended availability
5. Tie the reminder to preparation or departure, not the event start
6. Write wording that names the next physical action
7. Cap the chain at two nudges plus a summary
8. Stop the chain the moment the task is done or dropped

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Quoting free time that vanishes once travel and transition buffers are added.
- Reminder chains that nag identically until they are muted and then missed when it matters.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

Concrete slots with timezone labels and buffer assumptions stated. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Habit Cue Scheduling: Attach a small general-wellness habit to an existing daily cue (after breakfast, after the commute) and track completion without streak-shaming. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
