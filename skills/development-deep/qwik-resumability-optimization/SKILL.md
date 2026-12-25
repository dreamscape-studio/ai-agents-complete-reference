---
name: qwik-resumability-optimization
description: "Use when: Qwik site hydration cost and resumability design."
license: MIT
---

# Qwik Resumability Optimization

Category: frontend

## When to use

Qwik site hydration cost and resumability design. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Pages
- Interactivity
- Server framework

## Steps

1. Use component$ lazy boundaries for event handlers.
2. Serialise state in HTML; avoid hydration replay.
3. Prefetch bundles on visibility or hover intent.
4. Measure TTI and JS executed on load, not just shipped.
5. Integrate Qwik City routing and loaders server-side.
6. Audit third-party scripts negating resumability gains.

## Outputs

- Resumable pages with near-zero initial JS execution.

## Limits and pitfalls

- Resumability requires serialisable closures discipline.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
