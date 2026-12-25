---
name: crash-report-triage
description: "Use when: Crash reports pile up; priorities and groupings unclear."
license: MIT
---

# Crash Report Triage

## When to use

Crash reports pile up; priorities and groupings unclear.

## Inputs

Crash reporter data; release versions; user impact.

## Steps

1. Group by signature; merge duplicates with same root cause
2. Rank by affected users and version recency
3. Check if top crashes are new regressions or long-standing
4. Extract minimal reproduction from breadcrumbs/state
5. Assign fix or explicit wont-fix per top group

## Output

Ranked crash groups with owners and next steps.

## Quality checks

- User impact quantified
- regressions flagged
- top groups reproduced or explained

## Limits

Raw count misleads when one user crashes repeatedly.
