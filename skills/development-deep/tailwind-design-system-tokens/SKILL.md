---
name: tailwind-design-system-tokens
description: "Use when: Tailwind classes drift from brand design tokens."
license: MIT
---

# Tailwind Design System Tokens

Category: frontend

## When to use

Tailwind classes drift from brand design tokens. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Design tokens
- Tailwind version
- Component library

## Steps

1. Define colors, spacing, fonts in theme config or CSS variables.
2. Ban arbitrary values via lint rule except documented cases.
3. Extract repeated class clusters into components, not @apply everywhere.
4. Use dark variant strategy matching product requirement.
5. Check contrast of token pairs for WCAG compliance.
6. Document tokens in Storybook with usage examples.

## Outputs

- Token-driven Tailwind with drift controls.

## Limits and pitfalls

- Copy-pasted class strings diverge silently across pages.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
