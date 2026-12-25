---
name: grpc-service-design
description: "Use when: Internal service RPC needs contract-first design with streaming options."
license: MIT
---

# gRPC Service Design

## When to use

Internal service RPC needs contract-first design with streaming options.

## Inputs

Service operations; latency needs; language mix.

## Steps

1. Define protobuf messages with field-number discipline
2. Choose unary vs streaming per operation by data shape
3. Set deadlines/timeouts on every call; propagate cancellation
4. Version packages; never reuse field numbers
5. Plan load balancing for long-lived connections

## Output

gRPC service contract with deadline policy.

## Quality checks

- Field numbers governed
- deadlines everywhere
- LB planned

## Limits

No deadlines means hung calls pile up threads.
