---
name: geojson-data-cleaning-workflow
description: "Use when: cleaning GeoJSON geometry, properties, and winding order."
license: MIT
---

# GeoJSON Data Cleaning Workflow

Category: maps

## When to use

Reach for this skill when the work calls for cleaning GeoJSON geometry, properties, and winding order. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Map question, extent, scale, and audience
- Source data with date, CRS, and licence
- Print or screen output specification

## Steps

1. Define the map question, extent, scale, and audience before styling anything.
2. Audit source data: coordinate system, completeness, date, licence, and attribution.
3. Build the analysis and symbology around cleaning GeoJSON geometry, properties, and winding order.
4. Verify validators pass and feature counts are preserved; sanity-check known places and totals against the source data.
5. Design legend, labels, and scale/north reference; resolve label collisions manually.
6. Export at final size and resolution; archive data, style, and project files together.

## Outputs

- Final map at print/screen specification
- Archived project with data and styles
- Attribution and data-date note on the map

## Limits

- Respect data licences and required attribution wording.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
