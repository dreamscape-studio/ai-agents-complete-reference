---
name: adonisjs-fullstack-typescript
description: "Use when: AdonisJS full-stack TypeScript application structure."
license: MIT
---

# AdonisJS Fullstack TypeScript

Category: backend

## When to use

AdonisJS full-stack TypeScript application structure. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Features
- Auth
- Database lucid orm

## Steps

1. Controllers thin; services hold business logic.
2. Validators VineJS schemas per request type.
3. Lucid models relations and query scopes defined.
4. Auth guards session vs access tokens per client type.
5. Queues via BullMQ integration for background jobs.
6. Functional tests with Japa test runner.

## Outputs

- Structured AdonisJS application.

## Limits and pitfalls

- Smaller ecosystem than Express/Nest; evaluate packages.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
