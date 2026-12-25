---
name: infinite-scroll-design
description: "Use when: Long feeds need paging without losing position or footer access."
license: MIT
---

# Infinite Scroll Design

## When to use

Long feeds need paging without losing position or footer access.

## Inputs

Feed data; item heights; back-navigation needs.

## Steps

1. Use cursor pagination under the scroll trigger
2. Preserve scroll position on back navigation
3. Provide footer access or load-more alternative
4. Virtualize DOM for very long sessions
5. Announce new content politely to assistive tech

## Output

Feed design with position restoration.

## Quality checks

- Back restores position
- footer reachable
- DOM bounded

## Limits

Infinite scroll without position restore punishes exploration.
