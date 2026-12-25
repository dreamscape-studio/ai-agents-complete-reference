---
name: react-state-colocation
description: "Use when: React re-renders whole tree on small state changes."
license: MIT
---

# React State Colocation

Category: frontend

## When to use

React re-renders whole tree on small state changes. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Component tree
- State locations
- Profiler traces

## Steps

1. Profile with React DevTools Profiler before moving state.
2. Colocate state to lowest common ancestor of consumers.
3. Split context by update frequency: theme vs form state.
4. Memoise expensive children with React.memo only with stable props.
5. Use useTransition for non-urgent updates keeping input responsive.
6. Virtualise long lists with TanStack Virtual.

## Outputs

- Render scope reduced with profiler evidence.

## Limits and pitfalls

- Premature memo everywhere adds comparison cost and complexity.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
