---
name: race-condition-debug
description: "Use when: Intermittent wrong results suggest concurrent access ordering bugs."
license: MIT
---

# Race Condition Debug

## When to use

Intermittent wrong results suggest concurrent access ordering bugs.

## Inputs

Failing scenario; concurrency model; logs with timestamps.

## Steps

1. Identify shared state and its unsynchronized access points
2. Add sequence logging around the suspected window
3. Force interleavings with delays or stress loops to reproduce
4. Fix with lock, atomic, queue, or immutability as fits
5. Stress-test the fixed path many iterations

## Output

Reproduced race with ordering fix and stress evidence.

## Quality checks

- Reproduction before fix
- many clean iterations after
- fix matches contention level

## Limits

Sleep-based fixes hide races; they do not fix them.
