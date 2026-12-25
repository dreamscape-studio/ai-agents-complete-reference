---
name: alpinejs-lightweight-interactivity
description: "Use when: Alpine.js sprinkles of interactivity on server pages."
license: MIT
---

# Alpine.js Lightweight Interactivity

Category: frontend

## When to use

Alpine.js sprinkles of interactivity on server pages. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Pages
- Components
- Csp constraints

## Steps

1. x-data components scoped per widget.
2. Use Alpine.store for shared cart or menu state.
3. CSP build when inline expressions blocked by policy.
4. x-transition for enter/leave animations declarative.
5. Avoid duplicating server state in Alpine objects.
6. Test interactions with Playwright on key widgets.

## Outputs

- Lightweight interactivity without build step.

## Limits and pitfalls

- Alpine beyond sprinkles becomes unmaintainable spaghetti.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
