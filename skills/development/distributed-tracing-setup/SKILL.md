---
name: distributed-tracing-setup
description: "Use when: Requests cross services and latency ownership is disputed."
license: MIT
---

# Distributed Tracing Setup

## When to use

Requests cross services and latency ownership is disputed.

## Inputs

Service inventory; tracing backend; sampling budget.

## Steps

1. Adopt standard context propagation headers
2. Instrument entry, exit, and database spans first
3. Set sampling: head-based plus error-biased retention
4. Name spans by operation, not by URL with IDs
5. Validate one request trace across all services

## Output

End-to-end traces with sane sampling.

## Quality checks

- Full request visible
- span names low-cardinality
- sampling cost bounded

## Limits

Tracing everything at 100 percent can cost more than the service.
