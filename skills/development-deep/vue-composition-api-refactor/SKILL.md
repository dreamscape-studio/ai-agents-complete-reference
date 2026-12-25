---
name: vue-composition-api-refactor
description: "Use when: Vue Options API component outgrew maintainability."
license: MIT
---

# Vue Composition API Refactor

Category: frontend

## When to use

Vue Options API component outgrew maintainability. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Vue 3 version
- Component size
- Shared logic

## Steps

1. Extract composables useX for reusable stateful logic.
2. Use ref for primitives, reactive for objects, toRefs when destructuring.
3. Type props and emits with defineProps and defineEmits generics.
4. Replace watchers with computed where derivation is pure.
5. Use Pinia stores for cross-component state, not global refs.
6. Test composables in isolation with Vitest.

## Outputs

- Composable-based component with typed interface.

## Limits and pitfalls

- Reactive destructuring without toRefs loses reactivity silently.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
