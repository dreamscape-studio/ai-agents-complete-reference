---
name: incident-postmortem
description: "Use when: An incident needs blameless analysis and durable fixes."
license: MIT
---

# Incident Postmortem

## When to use

An incident needs blameless analysis and durable fixes.

## Inputs

Timeline; logs/traces; responder notes; customer impact.

## Steps

1. Reconstruct timeline from evidence, not memory
2. Identify contributing factors, not a single root cause
3. Separate detection, mitigation, and prevention gaps
4. Assign corrective actions with owners and dates
5. Publish internally; track actions to completion

## Output

Postmortem with owned corrective actions.

## Quality checks

- Timeline evidence-based
- actions owned/dated
- blameless language

## Limits

Postmortem without tracked actions is storytelling.
