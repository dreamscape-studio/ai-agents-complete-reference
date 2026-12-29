---
name: workout-schedule-planner
description: "Use to schedule workouts around recovery, equipment, and real availability."
license: MIT
---

# Workout Schedule Planner

## When to use

Use to schedule workouts around recovery, equipment, and real availability.

## Inputs

- Fitness goal
- available days
- equipment
- injury history
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Set weekly sessions you can sustain on a bad week, not best week.
2. Alternate muscle groups or intensity to allow recovery.
3. Write each session's exercises, sets, and progression rule.
4. Plan a minimum session for busy days.
5. Log performance and review progression monthly.

## Output

A workout schedule with progression and minimum session.

## Quality checks

- Sustainable on bad weeks.
- Recovery built in.
- Progression rule explicit.

## Limits

- Adapt the system to the person's real capacity, health, caring duties, and work constraints; a plan that only works on a perfect week is a failed plan.
- Do not invent deadlines, commitments, or other people's availability. Confirm anything that depends on someone else.
- Productivity methods do not treat medical, mental-health, or sleep disorders. If exhaustion or insomnia persists, suggest qualified professional help instead of more optimisation.
