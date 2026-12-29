---
name: daily-priority-planner
description: "Use to pick the day's top priorities from a longer task list."
license: MIT
---

# Daily Priority Planner

## When to use

Use to pick the day's top priorities from a longer task list.

## Inputs

- Full task list
- calendar for today
- energy level
- deadlines
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Dump every candidate task without judging it.
2. Mark tasks with a hard deadline today or a person waiting.
3. Choose one most important task that makes the day a win.
4. Add at most two supporting priorities and timebox each.
5. Move everything else to a later list so it stops competing.

## Output

A daily plan with one main task, two supports, and timeboxes.

## Quality checks

- Only three priorities, not ten.
- Deadlines and waiting people checked.
- Deferred tasks parked visibly.

## Limits

- Adapt the system to the person's real capacity, health, caring duties, and work constraints; a plan that only works on a perfect week is a failed plan.
- Do not invent deadlines, commitments, or other people's availability. Confirm anything that depends on someone else.
- Productivity methods do not treat medical, mental-health, or sleep disorders. If exhaustion or insomnia persists, suggest qualified professional help instead of more optimisation.
