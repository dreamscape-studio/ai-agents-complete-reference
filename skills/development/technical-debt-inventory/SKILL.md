---
name: technical-debt-inventory
description: "Use when: Debt is anecdotal and never prioritized against features."
license: MIT
---

# Technical Debt Inventory

## When to use

Debt is anecdotal and never prioritized against features.

## Inputs

Codebase; incident/bug history; team pain points.

## Steps

1. Collect items from TODOs, workarounds, recurring incidents
2. Record cost of delay per item: slowdown, bugs, blocked work
3. Estimate fix effort in ranges
4. Score interest-per-month versus fix cost
5. Propose paydown slice fitting beside features

## Output

Debt register ranked by interest vs fix cost.

## Quality checks

- Owner area and cost-of-delay per item
- top items tied to real pain

## Limits

Cosmetic issues with no ongoing cost are not debt.
