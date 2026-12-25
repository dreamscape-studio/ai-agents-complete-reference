---
name: dataset-versioning-setup
description: "Use when: Datasets change silently; experiments irreproducible."
license: MIT
---

# Dataset Versioning Setup

## When to use

Datasets change silently; experiments irreproducible.

## Inputs

Data storage; experiment tracking; team size.

## Steps

1. Version datasets immutably; never overwrite in place
2. Record lineage: source snapshot, code, parameters
3. Link model runs to exact dataset version
4. Set retention for old versions by storage cost
5. Make version retrieval one command for reproduction

## Output

Versioned datasets linked to experiments.

## Quality checks

- Immutable versions
- runs linked
- retrieval easy

## Limits

Dataset named final_v2_really.csv is not versioning.
