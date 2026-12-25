---
name: api-versioning-plan
description: "Use when: Breaking API changes must ship without breaking existing clients."
license: MIT
---

# API Versioning Plan

## When to use

Breaking API changes must ship without breaking existing clients.

## Inputs

Client inventory; change list; support policy.

## Steps

1. Classify changes breaking vs additive honestly
2. Choose versioning mechanism matching client control
3. Run old and new in parallel with usage metrics
4. Communicate sunset dates with migration guide
5. Remove old version only when usage hits agreed floor

## Output

Versioning plan with sunset criteria.

## Quality checks

- Clients inventoried
- parallel-run metrics
- removal floor defined

## Limits

Versioning without usage data leads to permanent old versions.
