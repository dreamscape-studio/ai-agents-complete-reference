---
name: row-level-security-design
description: "Use when: Multi-tenant data isolation must be enforced in database."
license: MIT
---

# Row Level Security Design

## When to use

Multi-tenant data isolation must be enforced in database.

## Inputs

Tenancy model; tables; app roles; query patterns.

## Steps

1. Add tenant key to every tenant-owned table; index it
2. Write policies for select/insert/update/delete separately
3. Test cross-tenant access attempts as each role
4. Check performance: policy predicates use indexes
5. Bypass paths (admin/reporting) explicitly governed

## Output

RLS policies tested cross-tenant.

## Quality checks

- All operations policied
- cross-tenant tests fail closed
- perf checked

## Limits

RLS on select only leaves update/delete holes.
