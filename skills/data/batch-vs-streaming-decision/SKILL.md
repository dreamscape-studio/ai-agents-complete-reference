---
name: batch-vs-streaming-decision
description: "Use when: Processing latency needs vs complexity tradeoff undecided."
license: MIT
---

# Batch Vs Streaming Decision

## When to use

Processing latency needs vs complexity tradeoff undecided.

## Inputs

Freshness requirements; data rates; team skills.

## Steps

1. State actual decision latency need in minutes/seconds
2. Price streaming complexity: state, exactly-once, operations
3. Consider micro-batch as middle path
4. Prototype hardest streaming requirement (late data, joins)
5. Decide with cost over years, not demo appeal

## Output

Processing model decision with latency justification.

## Quality checks

- Latency need quantified
- micro-batch considered
- prototype evidence

## Limits

Real-time because fashionable burns budget without user benefit.
