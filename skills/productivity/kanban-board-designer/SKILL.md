---
name: kanban-board-designer
description: "Use to design a kanban board with workflow states and WIP limits."
license: MIT
---

# Kanban Board Designer

## When to use

Use to design a kanban board with workflow states and WIP limits.

## Inputs

- Workflow steps
- team size
- work item types
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Map actual workflow states including waiting states.
2. Set work-in-progress limits per column based on team size.
3. Define pull rules: when to start new work versus finish old.
4. Add card fields: owner, due date, blocked flag.
5. Review flow metrics weekly: lead time and stuck cards.

## Output

A kanban design with WIP limits and pull rules.

## Quality checks

- Waiting states visible.
- WIP limits enforced.
- Flow reviewed weekly.

## Limits

- Adapt the system to the person's real capacity, health, caring duties, and work constraints; a plan that only works on a perfect week is a failed plan.
- Do not invent deadlines, commitments, or other people's availability. Confirm anything that depends on someone else.
- Productivity methods do not treat medical, mental-health, or sleep disorders. If exhaustion or insomnia persists, suggest qualified professional help instead of more optimisation.
