---
name: framework-migration-plan
description: "Use when: Framework major upgrade or replacement looms."
license: MIT
---

# Framework Migration Plan

## When to use

Framework major upgrade or replacement looms.

## Inputs

Current/target versions; breaking change list; test coverage.

## Steps

1. Inventory breaking changes against actual usage
2. Upgrade dependencies in compatible steps first
3. Use codemods where available; review their output
4. Migrate module by module behind tests
5. Keep rollback point until target proven in production

## Output

Staged migration plan with codemod and rollback points.

## Quality checks

- Usage-based breakage list
- tests gate each module
- rollback kept

## Limits

Big-bang framework rewrite alongside feature work doubles risk.
