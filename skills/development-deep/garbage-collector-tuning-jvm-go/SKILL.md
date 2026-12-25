---
name: garbage-collector-tuning-jvm-go
description: "Use when: GC pauses in JVM or Go services under load."
license: MIT
---

# Garbage Collector Tuning JVM Go

Category: systems

## When to use

GC pauses in JVM or Go services under load. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Runtime
- Heap profile
- Latency target

## Steps

1. Profile allocation sites before tuning collector flags.
2. Go: set GOMEMLIMIT and tune GOGC from heap goal.
3. JVM: choose ZGC/G1 by pause target and heap size.
4. Reduce pointer-heavy structures scanning cost.
5. Pool buffers to cut allocation rate.
6. Measure pause percentiles under production-like load.

## Outputs

- GC tuned from allocation evidence.

## Limits and pitfalls

- Collector tuning cannot fix unbounded heap growth.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
