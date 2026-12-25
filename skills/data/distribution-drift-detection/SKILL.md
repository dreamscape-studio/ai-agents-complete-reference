---
name: distribution-drift-detection
description: "Use when: Input distributions shift; models and reports silently degrade."
license: MIT
---

# Distribution Drift Detection

## When to use

Input distributions shift; models and reports silently degrade.

## Inputs

Reference period data; current data; key columns.

## Steps

1. Choose drift metric per type: PSI/KS for numeric, chi-square categorical
2. Set thresholds from historical variability, not defaults
3. Monitor feature and target distributions separately
4. Alert with top shifted columns and magnitude
5. Link drift alerts to retraining/review decision

## Output

Drift monitors with historically calibrated thresholds.

## Quality checks

- Thresholds calibrated
- shifted columns named
- action linked

## Limits

Default thresholds alarm constantly or never.
