---
name: heatmap-density-visualization
description: "Use when: kernel-density heatmaps with tuned radius and opacity."
license: MIT
---

# Heatmap Density Visualization

Category: maps

## When to use

Reach for this skill when the work calls for kernel-density heatmaps with tuned radius and opacity. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Map question, extent, scale, and audience
- Source data with date, CRS, and licence
- Print or screen output specification

## Steps

1. Define the map question, extent, scale, and audience before styling anything.
2. Audit source data: coordinate system, completeness, date, licence, and attribution.
3. Build the analysis and symbology around kernel-density heatmaps with tuned radius and opacity.
4. Verify hotspots match known clusters in the raw points; sanity-check known places and totals against the source data.
5. Design legend, labels, and scale/north reference; resolve label collisions manually.
6. Export at final size and resolution; archive data, style, and project files together.

## Outputs

- Final map at print/screen specification
- Archived project with data and styles
- Attribution and data-date note on the map

## Limits

- Map projections distort area, distance, or direction; choose for the question.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
