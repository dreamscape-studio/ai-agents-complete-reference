---
name: rfm-analysis
description: "Use when: Customer value segmentation by recency, frequency, monetary."
license: MIT
---

# RFM Analysis

## When to use

Customer value segmentation by recency, frequency, monetary.

## Inputs

Transaction history; analysis date; margin data if any.

## Steps

1. Compute R/F/M per customer as of stated date
2. Score by quantiles or business thresholds, documented
3. Combine into named segments with suggested actions
4. Check segment migration over time
5. Validate segments against future revenue

## Output

RFM segments with action mapping.

## Quality checks

- Date stated
- scoring documented
- migration tracked

## Limits

RFM on revenue ignoring margin promotes unprofitable customers.
