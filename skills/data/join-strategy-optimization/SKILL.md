---
name: join-strategy-optimization
description: "Use when: Joins dominate query cost; strategy and order matter."
license: MIT
---

# Join Strategy Optimization

## When to use

Joins dominate query cost; strategy and order matter.

## Inputs

Tables/sizes; join keys; filters; plan.

## Steps

1. Verify join keys indexed and types match exactly
2. Push filters before joins to shrink inputs
3. Pre-aggregate many-side before joining where grain allows
4. Check for accidental cartesian from missing conditions
5. Compare hash/merge/nested-loop suitability by size

## Output

Join plan with input reduction evidence.

## Quality checks

- Type match verified
- filters pushed
- cartesian ruled out

## Limits

Joining on mismatched types disables index use silently.
