---
name: annotation-design-charts
description: "Use when: Charts need annotations explaining anomalies and events."
license: MIT
---

# Annotation Design Charts

## When to use

Charts need annotations explaining anomalies and events.

## Inputs

Chart; event timeline; audience knowledge.

## Steps

1. Annotate known events: launches, outages, policy changes
2. Label anomalies with investigated cause or unknown flag
3. Keep annotation text short; leader lines unobtrusive
4. Source annotations like data points
5. Remove annotations that merely restate axis values

## Output

Annotated chart with sourced event markers.

## Quality checks

- Events sourced
- unknowns flagged
- text concise

## Limits

Unannotated anomaly invites wrong causal stories.
