---
name: kpi-definition-workshop
description: "Use when: KPIs disputed because definitions differ per team."
license: MIT
---

# KPI Definition Workshop

## When to use

KPIs disputed because definitions differ per team.

## Inputs

Candidate metrics; data sources; stakeholders.

## Steps

1. Define each KPI: formula, grain, filters, owner
2. Reconcile conflicting definitions into one canonical
3. Document exclusions and known caveats
4. Implement once in semantic layer; reuse everywhere
5. Publish definitions where consumers see numbers

## Output

Canonical KPI definitions in semantic layer.

## Quality checks

- Formula/filters/owner per KPI
- single implementation
- caveats published

## Limits

Same KPI name, three formulas, endless meetings.
