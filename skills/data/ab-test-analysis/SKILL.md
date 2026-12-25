---
name: ab-test-analysis
description: "Use when: Experiment results need valid statistical reading before shipping."
license: MIT
---

# A/B Test Analysis

## When to use

Experiment results need valid statistical reading before shipping.

## Inputs

Experiment design; assignment data; primary metric.

## Steps

1. Verify randomization balance and sample ratio mismatch
2. Analyze pre-registered primary metric first
3. Report effect size with confidence interval, not p alone
4. Check guardrail metrics and segment heterogeneity
5. Decide ship/no-ship/extend by pre-set criteria

## Output

Experiment readout with effect sizes and guardrails.

## Quality checks

- SRM checked
- CI reported
- decision criteria pre-set

## Limits

Peeking and stopping at significance inflates false positives.
