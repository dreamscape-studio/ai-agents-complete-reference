---
name: deadlock-diagnosis
description: "Use when: Processes hang holding locks in a cycle."
license: MIT
---

# Deadlock Diagnosis

## When to use

Processes hang holding locks in a cycle.

## Inputs

Thread dumps; lock acquisition sites; hang timeline.

## Steps

1. Capture thread dumps during the hang, not after restart
2. Build lock-order graph from acquisition sites
3. Find inconsistent ordering or lock-held callbacks
4. Impose global lock ordering or shrink critical sections
5. Add lock timeouts with diagnostics as safety net

## Output

Lock-order fix with dump evidence.

## Quality checks

- Cycle shown in dumps
- ordering rule documented
- timeouts alert

## Limits

Do not restart-and-hope; capture evidence during hang.
