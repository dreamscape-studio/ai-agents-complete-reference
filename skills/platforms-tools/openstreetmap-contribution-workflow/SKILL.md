---
name: openstreetmap-contribution-workflow
description: "Use when: mapping work in OpenStreetMap Contribution Workflow is required, using iD editor, changesets, tags, and validation warnings."
license: MIT
---

# OpenStreetMap Contribution Workflow

Category: platforms-tools

## When to use

Mapping work in OpenStreetMap Contribution Workflow is required, using iD editor, changesets, tags, and validation warnings.

## Inputs

Area of interest, data layers and their sources, coordinate reference system, and output format.

## Steps

1. Confirm the coordinate reference system and units of every layer before combining them.
2. Load and style data in OpenStreetMap Contribution Workflow using iD editor, changesets, tags, and validation warnings, checking alignment against a known reference layer.
3. Clean attributes: consistent categories, no duplicate features, and documented sources and dates.
4. Design symbology for the audience: limited classes, colorblind-safe ramps, and a legend that explains itself.
5. Add scale bar, north arrow, attribution, and data caveats to any exported map.
6. Export at print or web resolution and inspect the output file, not just the editor preview.

## Outputs

An aligned, attributed map export with documented layers, CRS, and data sources.

## Limits and pitfalls

Misaligned CRS silently shifts features by hundreds of metres, and basemap or data licenses restrict reuse: record attribution and check terms before publishing.
