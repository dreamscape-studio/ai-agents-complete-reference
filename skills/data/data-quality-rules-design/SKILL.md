---
name: data-quality-rules-design
description: "Use when: Quality checks are ad hoc; failures discovered by consumers."
license: MIT
---

# Data Quality Rules Design

## When to use

Quality checks are ad hoc; failures discovered by consumers.

## Inputs

Critical tables; consumer needs; incident history.

## Steps

1. Derive rules from consumer decisions, not generic checks
2. Cover completeness, validity, uniqueness, consistency, timeliness
3. Set severity: block pipeline vs warn
4. Assign owner and response per failing rule
5. Track rule pass rates over time

## Output

Quality rule set with severities and owners.

## Quality checks

- Rules tied to decisions
- blocking vs warning set
- owners named

## Limits

Hundreds of unowned warnings equal no quality system.
