---
name: observability-opentelemetry-setup
description: "Use when: Services lack unified traces, metrics, logs."
license: MIT
---

# Observability Opentelemetry Setup

Category: cloud

## When to use

Services lack unified traces, metrics, logs. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Languages
- Collector
- Backend choice

## Steps

1. Instrument with OpenTelemetry SDKs and auto-instrumentation first.
2. Run collector as sidecar or daemonset with batching and tail sampling.
3. Propagate trace context across HTTP and messaging headers.
4. Correlate logs with trace_id in structured logging.
5. Define RED metrics per service from span data.
6. Set sampling to keep errors and slow traces always.

## Outputs

- Unified telemetry with trace-log correlation.

## Limits and pitfalls

- High-cardinality labels explode metrics cost; discipline attributes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
