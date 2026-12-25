---
name: vue-pinia-store-design
description: "Use when: Pinia stores organisation for Vue app scale."
license: MIT
---

# Vue Pinia Store Design

Category: frontend

## When to use

Pinia stores organisation for Vue app scale. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Domains
- Async actions
- Ssr needs

## Steps

1. Setup stores composition style for complex logic.
2. State minimal; getters computed derivations.
3. Actions handle async with error state fields.
4. Persist selected stores with plugin and versioning.
5. SSR state serialisation hydration checks.
6. Test stores with createPinia in Vitest.

## Outputs

- Domain Pinia stores tested.

## Limits and pitfalls

- Giant single store recreates Vuex monolith problems.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
