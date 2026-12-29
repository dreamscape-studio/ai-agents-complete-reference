---
name: workforce-planning-estimator
description: "Use to estimate headcount needs from workload drivers."
license: MIT
---

# Workforce Planning Estimator

## When to use

Use to estimate headcount needs from workload drivers.

## Inputs

- Workload volumes
- handling time per unit
- service targets
- attrition rate
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Identify the workload driver per role and its forecast.
2. Compute required hours from volume times handling time.
3. Apply shrinkage for leave, training, and meetings.
4. Add attrition replacement and hiring lead time.
5. Phase hiring by month against demand curve.

## Output

A headcount plan by role and month with assumptions.

## Quality checks

- Shrinkage applied explicitly.
- Attrition and lead time included.
- Hiring phased to demand, not flat.

## Limits

- This skill organises analysis and preparation; it is not legal, tax, or regulatory advice. Get qualified professional advice before signing contracts, franchising, hiring or firing decisions, or regulated commitments.
- Do not invent market data, customer evidence, or financial figures. Label every number as sourced, estimated, or assumed, and state what is unknown.
- Verify current prices, laws, platform rules, and competitor facts against primary sources before acting on them.
