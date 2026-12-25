---
name: skeleton-loading-design
description: "Use when: Loading states cause layout shift and perceived slowness."
license: MIT
---

# Skeleton Loading Design

## When to use

Loading states cause layout shift and perceived slowness.

## Inputs

Screen layouts; load time distribution; data dependencies.

## Steps

1. Skeleton shapes matching final layout dimensions
2. Show skeleton only after short delay to avoid flash
3. Prioritize above-fold content loading first
4. Reserve space for images/media to prevent shift
5. Measure cumulative layout shift before/after

## Output

Loading design with shift metrics.

## Quality checks

- CLS near zero
- no skeleton flash on fast loads
- layout reserved

## Limits

Spinners for full pages hide progress and shift layout.
