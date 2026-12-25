---
name: extract-function-refactor
description: "Use when: A long function mixes abstraction levels and is hard to test."
license: MIT
---

# Extract Function Refactor

## When to use

A long function mixes abstraction levels and is hard to test.

## Inputs

Function source; callers; existing tests.

## Steps

1. Mark seams where abstraction level changes; name each block by intent
2. Count locals each block reads/writes to size its parameters
3. Extract smallest self-contained block first, behavior identical
4. Run tests after each extraction
5. Inline back extractions that only forward arguments

## Output

Refactored function; structure-only diff.

## Quality checks

- Tests pass unchanged
- helper names state intent
- no parameter explosion

## Limits

No behavior or error-type changes; stop if the block has no test coverage.
