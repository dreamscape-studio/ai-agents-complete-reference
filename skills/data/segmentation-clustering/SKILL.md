---
name: segmentation-clustering
description: "Use when: Customers/entities need segments that drive different actions."
license: MIT
---

# Segmentation Clustering

## When to use

Customers/entities need segments that drive different actions.

## Inputs

Entity features; action options per segment; data quality.

## Steps

1. Choose features tied to decisions, scale appropriately
2. Try several k; judge by stability and interpretability
3. Profile segments in business terms, size and value
4. Validate segments predict future behavior differently
5. Assign new entities with saved model/rules

## Output

Actionable segments with profiles and assignment rule.

## Quality checks

- Stability checked
- profiles business-readable
- predictive difference shown

## Limits

Clusters nobody can name or act on are wasted compute.
