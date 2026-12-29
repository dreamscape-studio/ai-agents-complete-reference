---
name: critical-path-planner
description: "Use to find the critical path and float in a project schedule."
license: MIT
---

# Critical Path Planner

## When to use

Use to find the critical path and float in a project schedule.

## Inputs

- Tasks with durations and dependencies
- deadline
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Sequence tasks by dependency and duration.
2. Compute earliest start and finish forward through the network.
3. Compute latest dates backward from the deadline.
4. Identify zero-float tasks forming the critical path.
5. Protect critical tasks with buffers and early warnings.

## Output

A schedule with critical path and float per task.

## Quality checks

- Float computed, not guessed.
- Critical tasks buffered.
- Deadline feasibility stated.

## Limits

- Adapt the system to the person's real capacity, health, caring duties, and work constraints; a plan that only works on a perfect week is a failed plan.
- Do not invent deadlines, commitments, or other people's availability. Confirm anything that depends on someone else.
- Productivity methods do not treat medical, mental-health, or sleep disorders. If exhaustion or insomnia persists, suggest qualified professional help instead of more optimisation.
