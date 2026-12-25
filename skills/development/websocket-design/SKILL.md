---
name: websocket-design
description: "Use when: Real-time updates need connection lifecycle and scaling design."
license: MIT
---

# Websocket Design

## When to use

Real-time updates need connection lifecycle and scaling design.

## Inputs

Update frequency; client count; ordering needs.

## Steps

1. Define message protocol with types and versioning
2. Handle reconnect with backoff and state resync
3. Authenticate connection and per-channel authorization
4. Plan horizontal scaling: pub/sub fan-out layer
5. Set heartbeat and idle timeout policy

## Output

Real-time design with reconnect/resync.

## Quality checks

- Resync after disconnect proven
- channel auth enforced
- fan-out planned

## Limits

Broadcasting to all sockets does not scale past one server.
