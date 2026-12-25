---
name: data-quality-great-expectations
description: "Use when: Bad data reaches dashboards and ML models silently."
license: MIT
---

# Data Quality Great Expectations

Category: databases

## When to use

Bad data reaches dashboards and ML models silently. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Datasets
- Expectations
- Failure alerting

## Steps

1. Define expectations for nulls, ranges, uniqueness, freshness.
2. Run validation in pipeline before publishing tables.
3. Quarantine failing batches instead of partial loads.
4. Profile data to set thresholds from distributions.
5. Version expectation suites with the pipeline code.
6. Report data quality scores per dataset to owners.

## Outputs

- Quality-gated data publishing.

## Limits and pitfalls

- Expectations without owners become ignored noise.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
