---
name: data-archiving-strategy
description: "Use when: Old data bloats operational tables and backups."
license: MIT
---

# Data Archiving Strategy

## When to use

Old data bloats operational tables and backups.

## Inputs

Retention rules; access patterns; compliance needs.

## Steps

1. Classify data by age and access frequency
2. Move cold data to cheaper storage with query path retained
3. Preserve referential context for archived records
4. Verify restore/retrieval of archived data works
5. Automate lifecycle; monitor archive growth

## Output

Archiving lifecycle with retrieval proof.

## Quality checks

- Retrieval tested
- context preserved
- automation monitored

## Limits

Archiving without retrieval path is deletion with extra steps.
