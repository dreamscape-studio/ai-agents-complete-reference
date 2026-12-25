---
name: sse-realtime-design
description: "Use when: Server-to-client updates simpler than WebSocket may suffice."
license: MIT
---

# SSE Realtime Design

## When to use

Server-to-client updates simpler than WebSocket may suffice.

## Inputs

Update patterns; browser support; proxy constraints.

## Steps

1. Confirm one-way flow fits; else choose WebSocket
2. Design event types with IDs for resume via Last-Event-ID
3. Heartbeat comments to keep proxies from closing idle streams
4. Handle reconnect storms with jittered backoff guidance
5. Authenticate stream endpoint like any API

## Output

SSE design with resume and heartbeat.

## Quality checks

- Resume tested
- heartbeat set
- reconnect jitter documented

## Limits

Proxies buffering SSE silently delay events.
