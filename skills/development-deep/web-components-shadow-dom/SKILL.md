---
name: web-components-shadow-dom
description: "Use when: Reusable widget must work across frameworks."
license: MIT
---

# Web Components Shadow Dom

Category: frontend

## When to use

Reusable widget must work across frameworks. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Host frameworks
- Styling needs
- Event contract

## Steps

1. Define custom element with observedAttributes and lifecycle callbacks.
2. Encapsulate styles in shadow DOM; expose CSS custom properties.
3. Dispatch composed CustomEvents crossing shadow boundary.
4. Use slots for content projection instead of attribute HTML.
5. Register element once guardedly to avoid duplicate definition errors.
6. Test in plain HTML page without any framework.

## Outputs

- Framework-agnostic web component with event API.

## Limits and pitfalls

- Shadow DOM complicates form participation; use ElementInternals.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
