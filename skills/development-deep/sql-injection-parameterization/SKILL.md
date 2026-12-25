---
name: sql-injection-parameterization
description: "Use when: Legacy code concatenates SQL strings."
license: MIT
---

# SQL Injection Parameterization

Category: security

## When to use

Legacy code concatenates SQL strings. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Queries inventory
- Orm usage
- Database type

## Steps

1. Replace concatenation with parameterised queries everywhere.
2. Allowlist sort columns and table names that cannot bind.
3. Use ORM query builders correctly; raw fragments reviewed.
4. Test payloads from injection cheat sheets in staging.
5. Least-privilege DB user limits blast radius.
6. Log and alert on SQL errors spikes.

## Outputs

- Injection-proof data access layer.

## Limits and pitfalls

- Second-order injection via stored data still needs binding.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
