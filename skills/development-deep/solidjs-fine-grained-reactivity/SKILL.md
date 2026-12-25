---
name: solidjs-fine-grained-reactivity
description: "Use when: SolidJS app reactivity misunderstood by React-trained team."
license: MIT
---

# Solidjs Fine Grained Reactivity

Category: frontend

## When to use

SolidJS app reactivity misunderstood by React-trained team. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Components
- Signals
- Stores

## Steps

1. Use createSignal and createMemo; components run once.
2. Avoid destructuring props losing reactivity; use splitProps.
3. createEffect only for side effects, memos for derivation.
4. Use For and Show control flow components for lists/conditionals.
5. Stores with produce for nested immutable updates.
6. Test with solid-testing-library render.

## Outputs

- Idiomatic Solid app without React habits.

## Limits and pitfalls

- Component re-render mental model breaks Solid code.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
