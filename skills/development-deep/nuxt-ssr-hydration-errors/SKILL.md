---
name: nuxt-ssr-hydration-errors
description: "Use when: Nuxt SSR hydration mismatches break interactivity."
license: MIT
---

# Nuxt Ssr Hydration Errors

Category: frontend

## When to use

Nuxt SSR hydration mismatches break interactivity. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Server rendered markup
- Client-only apis
- Dates/random

## Steps

1. Wrap browser-only components in ClientOnly with fallback.
2. Render dates and random values after mount or pass from server.
3. Check invalid HTML nesting causing browser DOM repair.
4. Use useState for SSR-shared state instead of module globals.
5. Compare server HTML and client first render in devtools.
6. Test with JS disabled to verify SSR content completeness.

## Outputs

- Hydration-clean SSR pages.

## Limits and pitfalls

- Hydration errors often trace to extensions or locale differences.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
