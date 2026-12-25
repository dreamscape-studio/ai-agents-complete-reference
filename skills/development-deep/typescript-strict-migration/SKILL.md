---
name: typescript-strict-migration
description: "Use when: Enabling TypeScript strict mode on a large codebase."
license: MIT
---

# TypeScript Strict Migration

Category: languages

## When to use

Enabling TypeScript strict mode on a large codebase. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Tsconfig
- Error count by rule
- Team capacity

## Steps

1. Enable strict flags one at a time starting with noImplicitAny.
2. Use // @ts-expect-error with issue links instead of blanket any.
3. Fix null checks with discriminated unions rather than non-null assertions.
4. Run tsc --noEmit in CI and track remaining error count per flag.
5. Tighten lib types for DOM or Node APIs the code actually uses.
6. Ban new any via ESLint @typescript-eslint/no-explicit-any.

## Outputs

- Strict tsconfig with shrinking, tracked exceptions.

## Limits and pitfalls

- Strict mode catches null bugs but not wrong business logic.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
