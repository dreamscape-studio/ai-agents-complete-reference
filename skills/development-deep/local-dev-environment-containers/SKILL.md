---
name: local-dev-environment-containers
description: "Use when: Onboarding dev environment setup takes days."
license: MIT
---

# Local Dev Environment Containers

Category: devtools

## When to use

Onboarding dev environment setup takes days. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Services
- Dependencies
- Os variety

## Steps

1. Dev Containers devcontainer.json with pinned image.
2. Compose services for DB, cache, queue with healthchecks.
3. Post-create script installs deps and seeds data.
4. Forward ports declared; secrets via env not committed.
5. Test fresh clone to running app timing.
6. Codespaces or Gitpod compatibility where team uses them.

## Outputs

- One-click dev environment from clone.

## Limits and pitfalls

- Containerised dev on macOS file sync performance pitfalls.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
