---
name: data-lineage-tracking
description: "Use when: Impact analysis needs column-level lineage across pipelines."
license: MIT
---

# Data Lineage Tracking

## When to use

Impact analysis needs column-level lineage across pipelines.

## Inputs

Pipelines; warehouse; BI tools; critical reports.

## Steps

1. Capture lineage automatically from query/pipeline metadata
2. Cover BI layer, not only warehouse transforms
3. Use lineage for change impact before deprecating columns
4. Validate lineage on known critical report end to end
5. Assign owners where lineage shows orphan tables

## Output

Lineage map validated on critical reports.

## Quality checks

- BI included
- impact checks used
- orphans owned

## Limits

Manually maintained lineage diagrams rot immediately.
