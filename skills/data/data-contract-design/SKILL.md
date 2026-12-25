---
name: data-contract-design
description: "Use when: Producer/consumer expectations need explicit enforceable contract."
license: MIT
---

# Data Contract Design

## When to use

Producer/consumer expectations need explicit enforceable contract.

## Inputs

Dataset; consumers; quality needs; owner.

## Steps

1. Specify schema, semantics, freshness, quality thresholds
2. Encode contract as machine-checkable tests
3. Version contract; breaking changes need new version
4. Assign producer owner accountable for breaches
5. Monitor contract compliance; alert on breach

## Output

Enforceable data contract with owner.

## Quality checks

- Machine-checkable
- versioned
- breaches alerted

## Limits

Contract as wiki page enforces nothing.
