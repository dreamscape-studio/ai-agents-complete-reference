---
name: spring-boot-actuator-observability
description: "Use when: Spring Boot service lacks health and metrics visibility."
license: MIT
---

# Spring Boot Actuator Observability

Category: backend

## When to use

Spring Boot service lacks health and metrics visibility. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Actuator exposure
- Prometheus
- Deployment platform

## Steps

1. Expose health, info, metrics endpoints; secure the rest.
2. Add custom HealthIndicator for critical dependencies.
3. Tag Micrometer metrics with application and environment.
4. Use readiness/liveness groups for Kubernetes probes.
5. Enable distributed tracing with Micrometer Tracing bridge.
6. Never expose env or heapdump publicly.

## Outputs

- Observable service with probe-ready health groups.

## Limits and pitfalls

- Actuator endpoints are an attack surface if unsecured.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
