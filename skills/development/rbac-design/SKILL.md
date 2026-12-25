---
name: rbac-design
description: "Use when: Permissions are ad hoc checks scattered through code."
license: MIT
---

# RBAC Design

## When to use

Permissions are ad hoc checks scattered through code.

## Inputs

Roles; resources; actions; tenancy model.

## Steps

1. Inventory resources and actions before naming roles
2. Define permission checks at service layer, not only UI
3. Model role assignment scope: global vs per-tenant
4. Plan permission changes auditing
5. Test deny paths as thoroughly as allow paths

## Output

Role/permission matrix enforced server-side.

## Quality checks

- Matrix complete
- deny tested
- audit trail for changes

## Limits

Hiding buttons is not authorization.
