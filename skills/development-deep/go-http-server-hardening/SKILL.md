---
name: go-http-server-hardening
description: "Use when: Go HTTP server lacks timeouts and graceful shutdown."
license: MIT
---

# Go Http Server Hardening

Category: languages

## When to use

Go HTTP server lacks timeouts and graceful shutdown. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Server config
- Load balancer behaviour
- Deploy process

## Steps

1. Set ReadHeaderTimeout, ReadTimeout, WriteTimeout and IdleTimeout.
2. Implement graceful Shutdown with context deadline on SIGTERM.
3. Limit request body with http.MaxBytesReader on uploads.
4. Add middleware for request IDs, recovery and structured logging.
5. Configure TLS minimum version and cipher suites via crypto/tls.
6. Load test shutdown under traffic to prove no dropped requests.

## Outputs

- Hardened server draining cleanly on deploy.

## Limits and pitfalls

- WriteTimeout kills long-lived streaming responses; exempt those routes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
