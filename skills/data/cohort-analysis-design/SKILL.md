---
name: cohort-analysis-design
description: "Use when: User behavior over time needs cohort framing, not blended averages."
license: MIT
---

# Cohort Analysis Design

## When to use

User behavior over time needs cohort framing, not blended averages.

## Inputs

User events; acquisition dates; retention definition.

## Steps

1. Define cohort by first-seen/acquisition period consistently
2. Choose retention/action metric and window per cohort age
3. Compare cohorts at same age, not same calendar date
4. Segment cohorts by channel/plan to explain shifts
5. Watch cohort size shrinkage for statistical noise

## Output

Cohort table with same-age comparisons.

## Quality checks

- Age-aligned comparison
- segments explain shifts
- small cohorts flagged

## Limits

Blended retention hides deteriorating new cohorts.
