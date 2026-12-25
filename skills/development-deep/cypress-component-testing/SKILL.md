---
name: cypress-component-testing
description: "Use when: Cypress component tests for design system."
license: MIT
---

# Cypress Component Testing

Category: testing

## When to use

Cypress component tests for design system. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Components
- Props matrix
- Visual needs

## Steps

1. Mount components with realistic props and providers.
2. Test interactions: keyboard, focus, aria states.
3. Stub network at component boundary, not internals.
4. Snapshot only stable markup; assert behaviour primarily.
5. Run component suite faster than full E2E in CI.
6. Document component states in test names.

## Outputs

- Component tests covering interaction states.

## Limits and pitfalls

- Component tests miss routing and integration failures.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
