---
name: css-container-queries-layout
description: "Use when: Components must adapt to container not viewport width."
license: MIT
---

# CSS Container Queries Layout

Category: frontend

## When to use

Components must adapt to container not viewport width. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Component contexts
- Browser support
- Fallback needs

## Steps

1. Define container-type inline-size on card wrappers.
2. Use @container breakpoints for component-internal layout.
3. Keep viewport media queries for page-level structure only.
4. Provide fallback layout for older browsers via @supports.
5. Test component in narrow sidebar and wide main contexts.
6. Name containers when nesting to target correct ancestor.

## Outputs

- Container-responsive components reusable anywhere.

## Limits and pitfalls

- Container queries cannot style the container itself.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
