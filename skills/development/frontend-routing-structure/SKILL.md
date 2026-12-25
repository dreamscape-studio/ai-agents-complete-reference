---
name: frontend-routing-structure
description: "Use when: Routes grew organically; deep links, guards, and layouts are inconsistent."
license: MIT
---

# Frontend Routing Structure

## When to use

Routes grew organically; deep links, guards, and layouts are inconsistent.

## Inputs

Route inventory; auth rules; layout needs.

## Steps

1. Map routes to layouts and guard requirements
2. Make URLs shareable: state that matters lives in path/query
3. Define not-found and unauthorized destinations
4. Lazy-load route bundles by section
5. Redirect legacy URLs with a maintained map

## Output

Route map with guards, layouts, redirects.

## Quality checks

- Deep links restore state
- guards consistent
- legacy redirects tested

## Limits

Client-only route state breaks sharing and back-button expectations.
