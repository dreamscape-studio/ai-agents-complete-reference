# Workout Calendar Fitting

[Rene overview](../../README.md) | [Skills](../README.md)

Find realistic workout slots between fixed calendar commitments, treating exercise as a movable block that yields to meetings but not to vague intentions.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Find realistic workout slots between fixed calendar commitments, treating exercise as a movable block that yields to meetings but not to vague intentions. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Workout:** acceptable exercise windows, fixed commitments that cannot move, minimum useful session length.
- **Calendar:** date window, timezone, minimum gap and buffers.

## Workflow

1. Scan the calendar for gaps that fit the minimum session
2. Rank gaps by clash risk with meals, travel, and meetings
3. Hold the best slot as tentative until confirmed
4. Set one reminder tied to departure or preparation, not start time
5. Read availability with buffers applied, not raw gaps
6. Label every time with its timezone
7. Flag tentative and recurring items separately
8. Offer concrete slots rather than open-ended availability

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Booking exercise into gaps that only exist on paper because travel and changing time were ignored.
- Quoting free time that vanishes once travel and transition buffers are added.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The chosen slot, its fallback slot, and what it displaced. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Workout Calendar Fitting: Find realistic workout slots between fixed calendar commitments, treating exercise as a movable block that yields to meetings but not to vague intentions. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
