---
name: memory-leak-hunt
description: "Use when: Memory grows until restart; leak source unknown."
license: MIT
---

# Memory Leak Hunt

## When to use

Memory grows until restart; leak source unknown.

## Inputs

Heap snapshots over time; workload profile; runtime tooling.

## Steps

1. Capture heap snapshots at intervals under steady load
2. Diff retained objects by class and retainer path
3. Suspect caches, listeners, closures, unbounded queues first
4. Reproduce growth in a loop test before fixing
5. Verify flat memory over the same workload after fix

## Output

Leak source identified with before/after heap evidence.

## Quality checks

- Growth reproduced then eliminated
- retainer path named
- soak duration stated

## Limits

Do not raise heap limits as the fix; that only delays the crash.
