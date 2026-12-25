---
name: csharp-ef-core-query-tuning
description: "Use when: EF Core queries generate N+1 or huge SQL."
license: MIT
---

# C# Ef Core Query Tuning

Category: languages

## When to use

EF Core queries generate N+1 or huge SQL. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Dbcontext config
- Query shapes
- Database provider

## Steps

1. Project to DTOs with Select instead of loading full entities.
2. Use AsNoTracking for read-only queries.
3. Split queries with AsSplitQuery when including collections.
4. Inspect generated SQL via ToQueryString or logging.
5. Batch updates with ExecuteUpdate instead of load-modify-save loops.
6. Add indexes matching filtered and sorted columns via migrations.

## Outputs

- Tuned queries with inspected SQL and no N+1.

## Limits and pitfalls

- Client evaluation silently pulls tables into memory; watch warnings.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
