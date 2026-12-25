---
name: dbt-analytics-engineering
description: "Use when: Analytics SQL models untested and undocumented."
license: MIT
---

# dbt Analytics Engineering

Category: databases

## When to use

Analytics SQL models untested and undocumented. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Warehouse
- Source tables
- Model layers

## Steps

1. Layer models staging, intermediate, marts with naming conventions.
2. Add dbt tests: unique, not_null, relationships, accepted_values.
3. Document models and columns in schema YAML.
4. Use incremental models with merge strategy for large facts.
5. Snapshot slowly changing dimensions with dbt snapshots.
6. Run dbt build in CI on slim selection of changed models.

## Outputs

- Tested dbt project with documented marts.

## Limits and pitfalls

- dbt tests catch shape issues, not wrong business logic.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
