---
name: explain-plan-reading
description: "Use when: Execution plan output is opaque to the team."
license: MIT
---

# Explain Plan Reading

## When to use

Execution plan output is opaque to the team.

## Inputs

Plan output; schema stats; query.

## Steps

1. Read plan bottom-up following data flow
2. Compare estimated vs actual rows per node; find first big divergence
3. Identify node types: scans, joins, sorts, aggregates
4. Check stats freshness when estimates are wildly off
5. Summarize bottleneck in one sentence with evidence

## Output

Plan interpretation naming the bottleneck node.

## Quality checks

- Estimate divergence located
- stats checked
- bottleneck evidenced

## Limits

Reading only total cost hides where rows explode.
