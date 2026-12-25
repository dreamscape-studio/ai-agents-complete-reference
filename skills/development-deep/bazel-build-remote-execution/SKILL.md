---
name: bazel-build-remote-execution
description: "Use when: Bazel build setup for large polyglot codebase."
license: MIT
---

# Bazel Build Remote Execution

Category: devtools

## When to use

Bazel build setup for large polyglot codebase. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Languages
- Targets
- Remote cache/execution service

## Steps

1. Define BUILD targets with explicit deps; no glob exports.
2. Use bzlmod MODULE.bazel for external dependencies.
3. Remote cache first; remote execution when cache hit rate high.
4. Hermetic toolchains pinned per platform.
5. Query dependency graph with bazel query for impact analysis.
6. Migrate incrementally wrapping existing build scripts as genrules.

## Outputs

- Hermetic Bazel build with remote cache.

## Limits and pitfalls

- Bazel learning curve and BUILD maintenance overhead real.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
