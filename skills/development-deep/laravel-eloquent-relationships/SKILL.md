---
name: laravel-eloquent-relationships
description: "Use when: Laravel Eloquent queries slow or return wrong relations."
license: MIT
---

# Laravel Eloquent Relationships

Category: backend

## When to use

Laravel Eloquent queries slow or return wrong relations. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Models
- Relations
- Eager loading usage

## Steps

1. Define relations with explicit foreign keys where convention breaks.
2. Eager load with with() and constrain columns in closure.
3. Use withCount instead of loading collections to count.
4. Avoid lazy loading in Blade loops; enable preventLazyLoading in dev.
5. Add indexes on foreign keys via migrations.
6. Test relation queries with query log assertions.

## Outputs

- Eloquent relations without N+1 in views.

## Limits and pitfalls

- preventLazyLoading throws in production if left enabled carelessly.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
