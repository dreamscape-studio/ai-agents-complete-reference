---
name: report-automation-pipeline
description: "Use when: Manual recurring report should become scheduled, checked automation."
license: MIT
---

# Report Automation Pipeline

## When to use

Manual recurring report should become scheduled, checked automation.

## Inputs

Report spec; data sources; recipients; schedule.

## Steps

1. Freeze report definition: metrics, filters, format
2. Automate extraction/transformation with quality gates
3. Schedule delivery with failure alerts to owner
4. Include data-as-of timestamp and caveats in output
5. Keep manual override path for exceptional periods

## Output

Automated report with gates and failure alerts.

## Quality checks

- Definition frozen
- failures alert
- timestamp shown

## Limits

Automating an undefined report automates confusion faster.
