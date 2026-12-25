---
name: seasonality-detection
description: "Use when: Recurring patterns must be distinguished from noise and trend."
license: MIT
---

# Seasonality Detection

## When to use

Recurring patterns must be distinguished from noise and trend.

## Inputs

Multi-year series ideally; business calendar.

## Steps

1. Require multiple cycles before claiming seasonality
2. Test seasonal strength vs remainder variance
3. Align peaks with known calendar/business events
4. Check seasonality stability across years
5. Feed confirmed seasonality into forecast/planning

## Output

Seasonality verdict with strength measure.

## Quality checks

- Multiple cycles shown
- stability checked
- events aligned

## Limits

One year of data cannot prove annual seasonality.
