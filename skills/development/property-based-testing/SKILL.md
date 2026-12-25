---
name: property-based-testing
description: "Use when: Example tests miss edge cases in parsers/serializers/numeric logic."
license: MIT
---

# Property Based Testing

## When to use

Example tests miss edge cases in parsers/serializers/numeric logic.

## Inputs

Function invariants; generator library.

## Steps

1. State invariants: round-trip, idempotence, ordering, conservation, oracle
2. Generate valid and near-valid inputs incl. extremes
3. Shrink failures to minimal examples
4. Pin shrunk failures as regression tests
5. Weight generators toward historically buggy regions

## Output

Invariant tests; counterexamples pinned.

## Quality checks

- Invariants in plain language
- readable shrunk cases
- regressions kept

## Limits

No oracle, no property test; random inputs alone prove little.
