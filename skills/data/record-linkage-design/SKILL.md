---
name: record-linkage-design
description: "Use when: Two datasets must join on entities without shared IDs."
license: MIT
---

# Record Linkage Design

## When to use

Two datasets must join on entities without shared IDs.

## Inputs

Both datasets; common attributes; match quality needs.

## Steps

1. Profile attribute completeness/quality on both sides
2. Design blocking plus scoring as in fuzzy matching
3. Estimate false-match and missed-match rates on sample
4. Decide deterministic vs probabilistic by stakes
5. Publish match table with scores, not just joined result

## Output

Linkage with scored match table and error estimates.

## Quality checks

- Error rates estimated
- scores retained
- stakes drive method

## Limits

Joined output without scores hides match uncertainty downstream.
