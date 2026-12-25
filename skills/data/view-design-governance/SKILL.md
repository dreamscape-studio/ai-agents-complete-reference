---
name: view-design-governance
description: "Use when: Views proliferate, nest deeply, and break consumers."
license: MIT
---

# View Design Governance

## When to use

Views proliferate, nest deeply, and break consumers.

## Inputs

View inventory; consumers; underlying tables.

## Steps

1. Map view dependency chains; cap nesting depth
2. Define view contract: columns stable, changes additive
3. Replace view-on-view with modeled tables where performance demands
4. Document owner and purpose per view
5. Deprecate unused views with usage evidence

## Output

View catalog with contracts and owners.

## Quality checks

- Nesting capped
- contracts stated
- unused deprecated by evidence

## Limits

Renaming a view column breaks unknown consumers.
