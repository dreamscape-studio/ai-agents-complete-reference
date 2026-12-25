---
name: nestjs-module-architecture
description: "Use when: NestJS modules circular-import and leak providers."
license: MIT
---

# NestJS Module Architecture

Category: backend

## When to use

NestJS modules circular-import and leak providers. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Module graph
- Shared services
- Domain boundaries

## Steps

1. Define feature modules exporting only public providers.
2. Use forwardRef only as last resort; extract shared module instead.
3. Mark global modules sparingly for config and logging.
4. Apply interceptors for logging/transform, guards for auth, pipes for validation.
5. Test modules with TestingModule overriding providers.
6. Visualise dependency graph when cycles appear.

## Outputs

- Clean Nest module boundaries without cycles.

## Limits and pitfalls

- Circular imports in Nest fail at runtime, not compile time.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
