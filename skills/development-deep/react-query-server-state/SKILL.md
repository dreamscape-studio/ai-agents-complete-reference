---
name: react-query-server-state
description: "Use when: Server state tangled in Redux or component effects."
license: MIT
---

# React Query Server State

Category: frontend

## When to use

Server state tangled in Redux or component effects. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Api resources
- Caching needs
- Mutations

## Steps

1. TanStack Query keys structured per resource and params.
2. Stale time tuned per data volatility.
3. Mutations invalidate related queries; optimistic updates with rollback.
4. Prefetch on hover/route intent for perceived speed.
5. Error retry policy distinguishing 4xx from 5xx.
6. Devtools inspection of cache during development.

## Outputs

- Server state managed by query cache.

## Limits and pitfalls

- Client state and server state separation still needs discipline.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
