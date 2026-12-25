---
name: sample-size-calculation
description: "Use when: Experiment/survey needs size for detectable meaningful effect."
license: MIT
---

# Sample Size Calculation

## When to use

Experiment/survey needs size for detectable meaningful effect.

## Inputs

Baseline rate/variance; minimum detectable effect; power/alpha.

## Steps

1. Set MDE from business significance, not hope
2. Compute size with baseline variance and allocation ratio
3. Adjust for clustering/repeated measures if present
4. Convert to runtime using actual traffic rates
5. State what effects the test cannot detect

## Output

Sample size with runtime and detection limits.

## Quality checks

- MDE business-based
- runtime realistic
- limits stated

## Limits

Underpowered tests produce inconclusive noise dressed as answers.
