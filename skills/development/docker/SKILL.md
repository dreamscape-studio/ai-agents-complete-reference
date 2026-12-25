---
name: docker
description: "Use when: Building, running, debugging, or managing Docker containers, Compose files, networking, and registries."
license: MIT
---

# Docker

- Source: greedychipmunk/agent-skills (`docker`)
- Author: Dawson Blackhouse (greedychipmunk)
- Licence: MIT
- Source URL: https://github.com/greedychipmunk/agent-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Building, running, debugging, or managing Docker containers, Compose files, networking, and registries.

## Inputs

Dockerfile/Compose files, target environment, image size/security constraints.

## Steps

1. Inspect existing Dockerfile, Compose, and .dockerignore before changing anything.
2. Use pinned base images, multi-stage builds, non-root user, and minimal runtime layers.
3. Order layers for cache reuse; copy dependency manifests before source.
4. Define healthchecks, resource limits, volumes, networks, and environment handling without baking secrets into images.
5. Build and run the image; verify the process, ports, logs, and a smoke request.
6. Scan/tag/push only when authorized, with immutable tags rather than relying on latest.

## Outputs

Working Dockerfile/Compose changes, build and smoke-test evidence, image size, and run instructions.

## Limits and pitfalls

Never put secrets in image layers or build args. Do not claim a registry push or scan happened unless it did.
