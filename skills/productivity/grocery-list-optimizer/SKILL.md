---
name: grocery-list-optimizer
description: "Use to build a grocery list that cuts cost and forgotten items."
license: MIT
---

# Grocery List Optimizer

## When to use

Use to build a grocery list that cuts cost and forgotten items.

## Inputs

- Meal plan
- pantry inventory
- store layout
- budget
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Check pantry and fridge before listing anything.
2. List by store section in walking order.
3. Mark staples running low even if not in this week's meals.
4. Compare unit prices for bulk decisions on the spot.
5. Set a list-freeze rule to stop impulse additions at home.

## Output

An optimised grocery list in store order.

## Quality checks

- Pantry checked first.
- Unit price compared.
- Staples included.

## Limits

- Adapt the system to the person's real capacity, health, caring duties, and work constraints; a plan that only works on a perfect week is a failed plan.
- Do not invent deadlines, commitments, or other people's availability. Confirm anything that depends on someone else.
- Productivity methods do not treat medical, mental-health, or sleep disorders. If exhaustion or insomnia persists, suggest qualified professional help instead of more optimisation.
