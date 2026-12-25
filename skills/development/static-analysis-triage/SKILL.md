---
name: static-analysis-triage
description: "Use when: Analyzer reports hundreds of findings; priorities unclear."
license: MIT
---

# Static Analysis Triage

## When to use

Analyzer reports hundreds of findings; priorities unclear.

## Inputs

Analyzer report; criticality map; incident history.

## Steps

1. Group findings by rule and module for systemic patterns
2. Rank by exploitability and blast radius, not count
3. Hand-verify samples to estimate false-positive rate
4. Fix true positives in risk order; justify suppressions inline
5. Tune config so fixed classes stay fixed in CI

## Output

Prioritized fixes; documented false positives.

## Quality checks

- Top risks hand-verified
- suppressions reasoned
- CI gate prevents regression

## Limits

No bulk suppression to reach zero.
