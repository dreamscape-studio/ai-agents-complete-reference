---
name: replication-lag-diagnosis
description: "Use when: Read replicas lag; users see stale data after writes."
license: MIT
---

# Replication Lag Diagnosis

## When to use

Read replicas lag; users see stale data after writes.

## Inputs

Replication topology; lag metrics; write patterns.

## Steps

1. Measure lag trend vs write bursts and long transactions
2. Check replica apply bottlenecks: single-thread, conflicts, I/O
3. Identify huge transactions delaying apply
4. Route read-after-write traffic to primary where needed
5. Alert on lag thresholds tied to user impact

## Output

Lag root cause with routing/mitigation plan.

## Quality checks

- Lag correlated to cause
- read-your-writes handled
- alerts set

## Limits

Lag averages hide peak staleness users actually hit.
