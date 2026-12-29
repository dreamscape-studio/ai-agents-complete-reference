---
name: study-schedule-builder
description: "Use to build a study schedule covering all topics before an exam."
license: MIT
---

# Study Schedule Builder

## When to use

Use to build a study schedule covering all topics before an exam.

## Inputs

- Exam date
- topic list
- available hours
- topic difficulty
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. List topics and rate confidence honestly per topic.
2. Allocate hours proportional to weight and weakness.
3. Use spaced repetition: revisit topics at growing intervals.
4. Mix practice questions into every study block.
5. Reserve final days for mock exams and weak-topic repair.

## Output

A study schedule with spacing and mock exams.

## Quality checks

- Hours match weakness and weight.
- Practice questions included.
- Mocks before the exam.

## Limits

- Adapt the system to the person's real capacity, health, caring duties, and work constraints; a plan that only works on a perfect week is a failed plan.
- Do not invent deadlines, commitments, or other people's availability. Confirm anything that depends on someone else.
- Productivity methods do not treat medical, mental-health, or sleep disorders. If exhaustion or insomnia persists, suggest qualified professional help instead of more optimisation.
