---
name: sql-injection-review
description: "Use when: Query construction may allow injection through user input."
license: MIT
---

# SQL Injection Review

## When to use

Query construction may allow injection through user input.

## Inputs

Data access code; ORM usage; raw queries.

## Steps

1. Find string-concatenated queries and dynamic identifiers
2. Convert values to bound parameters everywhere
3. Allowlist dynamic table/column names and sort directions
4. Review ORM raw fragments and stored procedures
5. Test payloads against staging endpoints

## Output

Injection review with parameterized queries.

## Quality checks

- No concatenated values remain
- identifiers allowlisted
- payload tests pass

## Limits

Escaping by hand is not parameterization.
