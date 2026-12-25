---
name: date-feature-engineering
description: "Use when: Timestamps need features capturing calendar and recency effects."
license: MIT
---

# Date Feature Engineering

## When to use

Timestamps need features capturing calendar and recency effects.

## Inputs

Timestamp fields; target behavior; timezone context.

## Steps

1. Extract calendar parts in local timezone of behavior
2. Add cyclical encoding for hour/day-of-week/month
3. Compute recency and elapsed-since-event features
4. Align holiday/event calendars relevant to domain
5. Validate no future information leaks into features

## Output

Date features with leakage check.

## Quality checks

- Local time used
- cyclical encoded
- leakage excluded

## Limits

UTC hour features blur local behavior patterns.
