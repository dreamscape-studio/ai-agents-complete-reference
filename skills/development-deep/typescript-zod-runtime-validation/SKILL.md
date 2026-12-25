---
name: typescript-zod-runtime-validation
description: "Use when: TypeScript types vanish at runtime where API data enters."
license: MIT
---

# TypeScript Zod Runtime Validation

Category: languages

## When to use

TypeScript types vanish at runtime where API data enters. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Api payloads
- Form data
- Env variables

## Steps

1. Define Zod schemas as source of truth and infer types with z.infer.
2. Parse at boundaries: fetch responses, env, localStorage, webhooks.
3. Use safeParse and map issues to field-level error messages.
4. Coerce numbers and dates explicitly; never trust JSON types.
5. Share schemas between client and server in a monorepo package.
6. Test schemas against recorded real payloads including edge cases.

## Outputs

- Runtime-validated boundaries with inferred static types.

## Limits and pitfalls

- Zod parsing on hot paths costs CPU; validate once at the edge.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
