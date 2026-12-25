---
name: python-venv-dependency-pinning
description: "Use when: Python environments drift between laptop, CI and production."
license: MIT
---

# Python Venv Dependency Pinning

Category: languages

## When to use

Python environments drift between laptop, CI and production. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Requirements files
- Python version
- Deployment target

## Steps

1. Pin direct and transitive deps with pip-tools pip-compile or uv lock.
2. Commit the lockfile and install with --require-hashes in CI.
3. Separate runtime and dev requirements to shrink production images.
4. Test upgrades in a branch with pip-compile --upgrade-package one at a time.
5. Record Python version in .python-version and CI matrix.
6. Audit with pip-audit and schedule monthly lock refreshes.

## Outputs

- Locked, hash-checked environment identical across machines.

## Limits and pitfalls

- Hash pinning breaks on different platforms for binary wheels; compile per platform if needed.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
