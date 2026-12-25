---
name: startup-time-optimization
description: "Use when: App or service startup is slow enough to hurt users or scaling."
license: MIT
---

# Startup Time Optimization

## When to use

App or service startup is slow enough to hurt users or scaling.

## Inputs

Startup trace; initialization code; cold/warm timings.

## Steps

1. Trace startup phases with timestamps
2. Defer non-critical initialization until after first usable state
3. Parallelize independent initialization steps
4. Cache or precompute expensive static work at build time
5. Measure cold and warm starts separately

## Output

Faster startup with phase timings.

## Quality checks

- Cold/warm both measured
- deferred work still completes
- no race introduced

## Limits

Do not defer security or correctness initialization.
