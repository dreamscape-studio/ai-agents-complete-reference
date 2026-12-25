---
name: javascript-event-loop-diagnosis
description: "Use when: Node.js latency spikes despite low CPU usage."
license: MIT
---

# JavaScript Event Loop Diagnosis

Category: languages

## When to use

Node.js latency spikes despite low CPU usage. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Node version
- Request traces
- Blocking code suspects

## Steps

1. Measure event-loop lag with perf_hooks monitorEventLoopDelay.
2. Search for synchronous fs, JSON.parse of huge payloads and crypto sync calls.
3. Move CPU work to worker_threads with structured-clone messages.
4. Break long loops with setImmediate yields only as a stopgap.
5. Check libuv threadpool saturation for DNS and fs via UV_THREADPOOL_SIZE.
6. Load test with autocannon and correlate lag with p99 latency.

## Outputs

- Event-loop lag graph tied to the blocking call.

## Limits and pitfalls

- Adding cluster workers hides but does not fix blocking code.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
