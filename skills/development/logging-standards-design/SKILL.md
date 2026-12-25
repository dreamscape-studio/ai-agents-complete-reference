---
name: logging-standards-design
description: "Use when: Logs inconsistent, unsearchable, or leaking sensitive data."
license: MIT
---

# Logging Standards Design

## When to use

Logs inconsistent, unsearchable, or leaking sensitive data.

## Inputs

Services; log platform; compliance constraints.

## Steps

1. Structured JSON with standard fields: time, level, service, correlation ID
2. Level policy: error actionable, warn degraded, info milestones
3. Redact secrets/PII at logger level, not per call site
4. Sampling strategy for high-volume debug paths
5. Retention tiers by level and compliance

## Output

Logging standard with redaction and retention.

## Quality checks

- Standard fields everywhere
- redaction automatic
- retention tiered

## Limits

Free-text logs defeat aggregation and alerting.
