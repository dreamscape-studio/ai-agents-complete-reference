---
name: render-performance-audit
description: "Use when: UI jank: dropped frames during scroll, typing, or animation."
license: MIT
---

# Render Performance Audit

## When to use

UI jank: dropped frames during scroll, typing, or animation.

## Inputs

Performance trace; component tree; target device class.

## Steps

1. Record trace on mid-range device, not flagship only
2. Find long tasks and layout thrash in frame timeline
3. Reduce re-renders via memoization or state colocation
4. Virtualize long lists; defer offscreen work
5. Re-trace same interaction for comparison

## Output

Smooth interaction with before/after traces.

## Quality checks

- Frame budget met on target device
- long tasks named
- same interaction compared

## Limits

Do not optimize render counts that do not affect frames.
