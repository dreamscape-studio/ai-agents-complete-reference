---
name: cpu-profiling-analysis
description: "Use when: CPU saturation with no obvious hot spot in code reading."
license: MIT
---

# CPU Profiling Analysis

## When to use

CPU saturation with no obvious hot spot in code reading.

## Inputs

Profiler output; production-like workload; recent changes.

## Steps

1. Profile under representative load, not idle or synthetic micro-load
2. Read flame graph top-down for widest self-time frames
3. Separate own code from library/runtime time
4. Fix hottest own-code frame; re-profile before next fix
5. Record before/after CPU at same throughput

## Output

Hot spot fixed with comparative profile evidence.

## Quality checks

- Same workload both profiles
- throughput held constant
- top frame addressed

## Limits

Micro-optimizing cold code wastes effort; profile decides.
