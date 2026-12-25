---
name: schema-inference-review
description: "Use when: Inferred schema from samples may misread types and optionality."
license: MIT
---

# Schema Inference Review

## When to use

Inferred schema from samples may misread types and optionality.

## Inputs

Sample files; full data access; target types.

## Steps

1. Infer from full scan or large sample, not first rows
2. Watch numeric-looking IDs, leading zeros, mixed types
3. Decide date/boolean formats per column explicitly
4. Mark nullable vs required from evidence plus domain
5. Lock schema in contract; alert on drift

## Output

Locked schema with drift alerts.

## Quality checks

- IDs preserved as strings
- formats explicit
- drift alerted

## Limits

First-100-rows inference misses rare type violations.
