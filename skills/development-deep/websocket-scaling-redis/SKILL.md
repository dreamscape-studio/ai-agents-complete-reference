---
name: websocket-scaling-redis
description: "Use when: WebSocket service cannot scale beyond one instance."
license: MIT
---

# Websocket Scaling Redis

Category: backend

## When to use

WebSocket service cannot scale beyond one instance. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Connection count
- Message patterns
- Redis availability

## Steps

1. Use Redis pub/sub or Streams adapter for cross-instance fanout.
2. Make handlers stateless; store session state in Redis.
3. Authenticate on upgrade request, authorise per channel join.
4. Heartbeat ping/pong to reap dead connections.
5. Backpressure: drop or coalesce slow consumer messages.
6. Load test with many idle connections, memory per socket measured.

## Outputs

- Horizontally scalable realtime layer.

## Limits and pitfalls

- Sticky sessions alone do not solve cross-instance messaging.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
