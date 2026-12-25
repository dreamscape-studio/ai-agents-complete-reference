---
name: htmx-hypermedia-interactions
description: "Use when: HTMX partial updates without SPA framework."
license: MIT
---

# HTMX Hypermedia Interactions

Category: frontend

## When to use

HTMX partial updates without SPA framework. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Server framework
- Partial templates
- Interactions

## Steps

1. Return HTML fragments from endpoints hx-get/hx-post targets.
2. Swap strategies innerHTML/outerHTML chosen per component.
3. Trigger client events via HX-Trigger headers for coordination.
4. Progressive enhancement forms work without JS first.
5. Loading indicators hx-indicator with disabled states.
6. Test fragments endpoints as HTML contract tests.

## Outputs

- Hypermedia UI with minimal JavaScript.

## Limits and pitfalls

- Complex client state still needs JS; know boundary.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
