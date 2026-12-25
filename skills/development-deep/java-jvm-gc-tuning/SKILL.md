---
name: java-jvm-gc-tuning
description: "Use when: Java GC pauses breach latency SLOs."
license: MIT
---

# Java JVM Gc Tuning

Category: languages

## When to use

Java GC pauses breach latency SLOs. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Heap size
- Allocation rate
- Gc logs
- Jdk version

## Steps

1. Enable GC logging with -Xlog:gc* and analyse pause distribution.
2. Choose G1 for balanced or ZGC for sub-millisecond pauses on large heaps.
3. Size heap from live set after full GC, not container limit alone.
4. Reduce allocation churn: escape analysis, avoid String concatenation loops.
5. Set -XX:MaxRAMPercentage in containers instead of fixed Xmx.
6. Benchmark with realistic load; GC tuning without load is guessing.

## Outputs

- GC choice and heap sized from measured live set.

## Limits and pitfalls

- Over-tuning flags across JDK versions creates fragile configs.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
