---
name: json-flattening-design
description: "Use when: Nested JSON needs flattening into tables without losing structure."
license: MIT
---

# JSON Flattening Design

## When to use

Nested JSON needs flattening into tables without losing structure.

## Inputs

Sample payloads; schema variations; target warehouse.

## Steps

1. Profile key paths, nesting depth, array cardinalities
2. Decide explode vs aggregate per array by analysis need
3. Name flattened columns with path prefixes to avoid collisions
4. Handle schema drift: new keys, type changes over time
5. Keep raw JSON alongside flattened for reprocessing

## Output

Flattening spec with drift handling and raw retention.

## Quality checks

- Collisions avoided
- drift detected
- raw retained

## Limits

Exploding every array multiplies rows unpredictably.
