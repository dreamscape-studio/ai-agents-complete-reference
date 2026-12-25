---
name: typescript-monorepo-project-references
description: "Use when: TypeScript monorepo builds slow and imports cross boundaries."
license: MIT
---

# TypeScript Monorepo Project References

Category: languages

## When to use

TypeScript monorepo builds slow and imports cross boundaries. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Packages
- Tsconfig layout
- Build tool

## Steps

1. Base tsconfig with strict options extended per package.
2. Project references with composite true for incremental builds.
3. Path aliases only within package; cross-package via package names.
4. Build with tsc -b and cache tsbuildinfo in CI.
5. Enforce boundaries eslint import restrictions per package.
6. Publish declaration maps for go-to-definition across packages.

## Outputs

- Incremental TS monorepo build with boundaries.

## Limits and pitfalls

- Project references require output structure discipline.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
