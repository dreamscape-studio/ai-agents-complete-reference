---
name: deduplication-strategy
description: "Use when: Duplicate records inflate counts and split entity history."
license: MIT
---

# Deduplication Strategy

## When to use

Duplicate records inflate counts and split entity history.

## Inputs

Dataset; candidate keys; survivorship needs.

## Steps

1. Define exact-duplicate vs same-entity-different-record
2. Choose matching keys; measure match rates per key
3. Set survivorship rules per field (latest, most complete, source priority)
4. Keep merge audit trail linking merged IDs
5. Validate counts and spot-check merged groups

## Output

Deduped dataset with survivorship rules and audit trail.

## Quality checks

- Match rates measured
- survivorship per field
- merges reversible via trail

## Limits

Deduping on name alone merges different people.
