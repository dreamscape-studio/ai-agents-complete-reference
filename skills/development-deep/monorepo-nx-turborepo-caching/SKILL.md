---
name: monorepo-nx-turborepo-caching
description: "Use when: Monorepo builds slow; task caching and affected detection."
license: MIT
---

# Monorepo Nx Turborepo Caching

Category: devtools

## When to use

Monorepo builds slow; task caching and affected detection. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Packages
- Task graph
- Ci provider

## Steps

1. Define task pipeline dependencies build before test.
2. Cache outputs keyed by inputs; remote cache for CI sharing.
3. Run affected only based on git base comparison.
4. Enforce module boundaries with lint rules per tag.
5. Version packages independently or fixed per release strategy.
6. Measure CI time before and after caching.

## Outputs

- Monorepo with affected builds and remote cache.

## Limits and pitfalls

- Cache poisoning from non-deterministic tasks causes phantom passes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
