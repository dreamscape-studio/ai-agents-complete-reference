---
name: container-image-hardening
description: "Use when: Container images carry bloat and known vulnerabilities."
license: MIT
---

# Container Image Hardening

## When to use

Container images carry bloat and known vulnerabilities.

## Inputs

Dockerfile; base image options; scan reports.

## Steps

1. Use minimal pinned base images; multi-stage builds
2. Run as non-root; drop unneeded capabilities
3. Scan images in CI; fail on fixable criticals
4. Remove shells/tools from production image where feasible
5. Sign images and verify at deploy

## Output

Hardened image with scan gate.

## Quality checks

- Non-root verified
- critical CVEs gated
- size reduced measurably

## Limits

Latest tag makes builds unreproducible and unauditable.
