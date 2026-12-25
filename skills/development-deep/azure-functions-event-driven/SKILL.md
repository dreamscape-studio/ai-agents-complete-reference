---
name: azure-functions-event-driven
description: "Use when: Azure Functions event processing design."
license: MIT
---

# Azure Functions Event Driven

Category: cloud

## When to use

Azure Functions event processing design. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Triggers
- Bindings
- Hosting plan consumption vs premium

## Steps

1. Choose trigger per source queue, blob, timer, HTTP.
2. Durable Functions orchestrations for multi-step workflows.
3. Idempotent handlers with message ID dedupe store.
4. Application Insights tracing per invocation.
5. Cold start mitigation premium plan pre-warmed instances.
6. Deployment slots staging swap for releases.

## Outputs

- Event-driven Azure Functions with tracing.

## Limits and pitfalls

- Consumption plan timeouts limit long processing.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
