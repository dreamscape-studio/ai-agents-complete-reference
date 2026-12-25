---
name: django-channels-realtime
description: "Use when: Django realtime features with Channels websockets."
license: MIT
---

# Django Channels Realtime

Category: backend

## When to use

Django realtime features with Channels websockets. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Consumers
- Channel layers
- Auth

## Steps

1. Async consumers with database_sync_to_async boundaries.
2. Redis channel layer for multi-instance groups.
3. Auth middleware stack for websocket scope user.
4. Group send throttling for high-frequency updates.
5. Heartbeat and reconnect logic client side.
6. Test consumers with WebsocketCommunicator.

## Outputs

- Realtime Django with channel layers.

## Limits and pitfalls

- Sync ORM calls in async consumer block event loop.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
