---
name: astro-islands-architecture
description: "Use when: Content site ships too much JavaScript for static pages."
license: MIT
---

# Astro Islands Architecture

Category: frontend

## When to use

Content site ships too much JavaScript for static pages. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Page types
- Interactive widgets
- Framework components

## Steps

1. Default to Astro components rendering zero JS.
2. Hydrate islands with client:visible or client:idle, rarely client:load.
3. Keep shared state between islands via nanostores or custom events.
4. Use content collections with Zod schemas for markdown.
5. Optimise images with astro:assets pipeline.
6. Measure JS per page in build output.

## Outputs

- Static pages with isolated interactive islands.

## Limits and pitfalls

- Every island framework runtime adds up; pick one framework.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
