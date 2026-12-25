---
name: dbt-model-design
description: "Use when: Transformation models need layering, tests, and documentation."
license: MIT
---

# dbt Model Design

## When to use

Transformation models need layering, tests, and documentation.

## Inputs

Source tables; modeling conventions; dbt project.

## Steps

1. Layer staging/intermediate/marts with naming conventions
2. Materialize by cost/freshness: view, table, incremental
3. Add schema tests: unique, not-null, relationships, accepted values
4. Document models/columns where consumers read
5. Slim CI: build only modified models and downstream

## Output

Layered dbt project with tests and docs.

## Quality checks

- Layers respected
- tests on keys
- slim CI working

## Limits

Business logic in staging models tangles lineage.
