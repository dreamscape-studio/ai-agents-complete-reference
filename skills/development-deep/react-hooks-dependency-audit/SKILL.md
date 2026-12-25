---
name: react-hooks-dependency-audit
description: "Use when: React effects loop, stale-close or double-fire."
license: MIT
---

# React Hooks Dependency Audit

Category: frontend

## When to use

React effects loop, stale-close or double-fire. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Component tree
- Effect list
- Strictmode behaviour

## Steps

1. Enable eslint-plugin-react-hooks exhaustive-deps as error.
2. Move event logic out of effects into handlers where possible.
3. Use refs for values effects read but should not react to.
4. Extract data fetching to TanStack Query instead of effect+state.
5. Test effects under StrictMode double-invoke in development.
6. Clean up subscriptions and abort controllers in every effect.

## Outputs

- Effects with correct dependencies and cleanup.

## Limits and pitfalls

- Suppressing exhaustive-deps hides stale closure bugs.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
