---
name: geocoding-address-batch-cleanup
description: "Use when: batch geocoding with match-score review queues."
license: MIT
---

# Geocoding Address Batch Cleanup

Category: maps

## When to use

Reach for this skill when the work calls for batch geocoding with match-score review queues. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Map question, extent, scale, and audience
- Source data with date, CRS, and licence
- Print or screen output specification

## Steps

1. Define the map question, extent, scale, and audience before styling anything.
2. Audit source data: coordinate system, completeness, date, licence, and attribution.
3. Build the analysis and symbology around batch geocoding with match-score review queues.
4. Verify low-score matches are manually resolved or flagged; sanity-check known places and totals against the source data.
5. Design legend, labels, and scale/north reference; resolve label collisions manually.
6. Export at final size and resolution; archive data, style, and project files together.

## Outputs

- Final map at print/screen specification
- Archived project with data and styles
- Attribution and data-date note on the map

## Limits

- Map projections distort area, distance, or direction; choose for the question.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
