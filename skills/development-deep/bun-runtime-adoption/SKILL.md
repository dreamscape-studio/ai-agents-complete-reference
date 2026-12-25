---
name: bun-runtime-adoption
description: "Use when: Evaluating Bun as Node replacement for a service."
license: MIT
---

# Bun Runtime Adoption

Category: languages

## When to use

Evaluating Bun as Node replacement for a service. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Dependencies with native addons
- Test suite
- Deployment target

## Steps

1. Run bun install and compare lockfile resolution against npm.
2. Execute existing test suite with bun test and note incompatibilities.
3. Benchmark cold start and HTTP throughput with realistic payloads.
4. Check node: module compatibility for fs, net and crypto usage.
5. Pin Bun version in CI; its release pace changes behaviour.
6. Keep Node fallback path until production metrics prove parity.

## Outputs

- Adoption report with compatibility and benchmark evidence.

## Limits and pitfalls

- Native addons and some npm packages still break under Bun.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
