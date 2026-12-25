---
name: rust-cargo-workspace-design
description: "Use when: Rust monorepo builds slowly and versions drift."
license: MIT
---

# Rust Cargo Workspace Design

Category: languages

## When to use

Rust monorepo builds slowly and versions drift. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Crates list
- Shared dependencies
- Release process

## Steps

1. Declare workspace.dependencies and inherit versions in members.
2. Split crates by compile-time boundaries, not folder aesthetics.
3. Use cargo check with sccache in CI to cache dependencies.
4. Set resolver 2 and feature unification deliberately per crate.
5. Publish internal crates with path plus version for crates.io readiness.
6. Run cargo tree -d to find duplicate dependency versions.

## Outputs

- Workspace with unified deps and fast incremental builds.

## Limits and pitfalls

- Too many tiny crates increase link times and API surface.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
