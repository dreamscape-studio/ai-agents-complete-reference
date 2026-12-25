---
name: graceful-shutdown-design
description: "Use when: Deploys drop in-flight requests and corrupt job state."
license: MIT
---

# Graceful Shutdown Design

## When to use

Deploys drop in-flight requests and corrupt job state.

## Inputs

Server framework; load balancer; job workers.

## Steps

1. Stop accepting new work; drain in-flight with deadline
2. Deregister from load balancer before closing listeners
3. Checkpoint or release job leases on shutdown signal
4. Close DB pools after drain completes
5. Test shutdown under load in staging

## Output

Graceful shutdown verified under load.

## Quality checks

- Drain deadline set
- LB deregistration ordered
- load-tested

## Limits

SIGKILL after short grace truncates long requests.
