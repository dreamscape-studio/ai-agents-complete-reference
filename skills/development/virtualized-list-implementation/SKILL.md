---
name: virtualized-list-implementation
description: "Use when: Thousands of rows freeze rendering and scrolling."
license: MIT
---

# Virtualized List Implementation

## When to use

Thousands of rows freeze rendering and scrolling.

## Inputs

Row count/heights; interaction needs; framework options.

## Steps

1. Window rendering to visible rows plus overscan
2. Handle variable row heights with measurement cache
3. Keep keyboard navigation and find-in-page tradeoffs explicit
4. Preserve scroll anchoring on data updates
5. Profile scroll frame rate with full dataset

## Output

Virtualized list with scroll performance evidence.

## Quality checks

- Smooth scroll at full size
- keyboard nav works
- anchoring stable

## Limits

Virtualizing short lists adds complexity for nothing.
