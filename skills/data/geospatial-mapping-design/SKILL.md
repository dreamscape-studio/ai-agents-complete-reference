---
name: geospatial-mapping-design
description: "Use when: Location data needs map design avoiding density illusions."
license: MIT
---

# Geospatial Mapping Design

## When to use

Location data needs map design avoiding density illusions.

## Inputs

Geo data; aggregation level; audience.

## Steps

1. Choose choropleth vs points vs hexbin by data type
2. Normalize choropleths by population/area where apt
3. Pick projection appropriate to region
4. Handle missing regions distinctly from zero
5. Test color scale for color-vision deficiency

## Output

Map design with normalization and CVD-safe scale.

## Quality checks

- Normalized rates
- missing vs zero distinct
- projection apt

## Limits

Raw counts choropleth maps population, not phenomenon.
