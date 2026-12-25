---
name: observability-instrumentation
description: "Use when: System behavior in production is a black box during incidents."
license: MIT
---

# Observability Instrumentation

## When to use

System behavior in production is a black box during incidents.

## Inputs

Service map; incident history; metrics/logs/traces tooling.

## Steps

1. Define golden signals per service: latency, traffic, errors, saturation
2. Instrument boundaries: requests, queries, queue operations
3. Add correlation IDs propagated across services
4. Structure logs with consistent fields, not free text
5. Verify dashboards answer last incident questions

## Output

Instrumented services with golden-signal dashboards.

## Quality checks

- Correlation end-to-end
- structured fields consistent
- incident questions answerable

## Limits

Cardinality explosions in labels destroy metrics systems.
