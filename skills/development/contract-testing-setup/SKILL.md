---
name: contract-testing-setup
description: "Use when: Producer/consumer services break each other silently."
license: MIT
---

# Contract Testing Setup

## When to use

Producer/consumer services break each other silently.

## Inputs

Consumers; producers; deployment independence.

## Steps

1. Capture consumer expectations as contract tests
2. Run contracts in producer CI pre-release
3. Version contracts with API versions in transitions
4. Pin contractual fields only, not incidental ones
5. Add can-i-deploy check to pipeline

## Output

Consumer-driven contracts gating releases.

## Quality checks

- Breaking change fails producer CI
- incidental fields unpinned
- versioning defined

## Limits

Skip for modules in one deployable; integration tests cheaper.
