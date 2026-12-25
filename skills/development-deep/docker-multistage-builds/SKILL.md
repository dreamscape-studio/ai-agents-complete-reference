---
name: docker-multistage-builds
description: "Use when: Docker images huge and slow to pull."
license: MIT
---

# Docker Multistage Builds

Category: cloud

## When to use

Docker images huge and slow to pull. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Dockerfile
- Base images
- Build tools

## Steps

1. Multi-stage: builder stage compiles, runtime stage copies artifacts.
2. Use slim or distroless runtime bases; pin by digest.
3. Order layers by change frequency for cache reuse.
4. Run as non-root user with read-only filesystem where possible.
5. Add HEALTHCHECK matching orchestrator expectations.
6. Scan with Trivy and fail CI on critical fixable CVEs.

## Outputs

- Small hardened image with scan gate.

## Limits and pitfalls

- Distroless lacks shell; debugging needs ephemeral containers.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
