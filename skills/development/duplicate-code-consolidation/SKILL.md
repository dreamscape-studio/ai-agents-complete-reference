---
name: duplicate-code-consolidation
description: "Use when: Same logic in several places; fixes land in only some copies."
license: MIT
---

# Duplicate Code Consolidation

## When to use

Same logic in several places; fixes land in only some copies.

## Inputs

Duplicate blocks; callers; divergence history.

## Steps

1. Diff copies to separate intentional variation from drift
2. Parameterize only real variation points
3. Place shared logic with the owning concept, not generic utils
4. Migrate one caller at a time comparing outputs
5. Pin previously divergent cases with tests

## Output

One canonical implementation; migrated callers.

## Quality checks

- Copies gone or justified
- variations are explicit parameters
- tests cover each

## Limits

Do not merge copies serving domains that will evolve apart.
