---
name: freshness-sla-monitoring
description: "Use when: Consumers need to know how current data is, per table."
license: MIT
---

# Freshness SLA Monitoring

## When to use

Consumers need to know how current data is, per table.

## Inputs

Pipelines; consumer decisions; update cadences.

## Steps

1. Define freshness SLA per table from decision timing
2. Measure lag from source event to queryable
3. Alert before SLA breach, not after
4. Display last-updated and SLA status where consumers look
5. Review breaches monthly for systemic causes

## Output

Freshness SLAs with pre-breach alerts.

## Quality checks

- Lag measured end-to-end
- status visible to consumers
- breaches reviewed

## Limits

Pipeline success time is not data freshness.
