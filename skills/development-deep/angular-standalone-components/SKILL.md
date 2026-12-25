---
name: angular-standalone-components
description: "Use when: Angular app migration from NgModules to standalone."
license: MIT
---

# Angular Standalone Components

Category: frontend

## When to use

Angular app migration from NgModules to standalone. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Angular version
- Module graph
- Lazy routes

## Steps

1. Convert leaf components first with standalone true and imports array.
2. Use provideRouter and lazy loadComponent routes.
3. Replace constructor injection with inject() where it clarifies.
4. Audit shared modules becoming import lists per component.
5. Run ng update schematics and fix template errors incrementally.
6. Verify bundle lazy chunks after migration.

## Outputs

- Standalone Angular app with lazy routes.

## Limits and pitfalls

- Mixing both styles long-term confuses new team members.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
