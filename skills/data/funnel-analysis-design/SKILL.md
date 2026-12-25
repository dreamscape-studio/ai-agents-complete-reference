---
name: funnel-analysis-design
description: "Use when: Conversion funnel drop-offs need precise stage definitions."
license: MIT
---

# Funnel Analysis Design

## When to use

Conversion funnel drop-offs need precise stage definitions.

## Inputs

Event taxonomy; funnel stages; time window.

## Steps

1. Define stage entry events and ordering rules
2. Set conversion window; handle repeat entries
3. Compute step and overall conversion with counts
4. Segment by channel/device to locate drop source
5. Validate event firing against raw samples

## Output

Funnel with validated stage definitions.

## Quality checks

- Window stated
- segments locate drop
- events validated

## Limits

Funnel stages defined by page views alone miscount app flows.
