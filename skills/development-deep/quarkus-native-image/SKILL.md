---
name: quarkus-native-image
description: "Use when: Quarkus service native image for fast startup."
license: MIT
---

# Quarkus Native Image

Category: backend

## When to use

Quarkus service native image for fast startup. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Extensions used
- Reflection needs
- Build resources

## Steps

1. Audit extensions for native-image support status.
2. Add reflection config for libraries using it dynamically.
3. Build with GraalVM Mandrel in container pipeline.
4. Measure startup and memory vs JVM mode honestly.
5. Test native binary in CI, not only JVM tests.
6. Watch build time and memory of native compilation.

## Outputs

- Native Quarkus binary with verified behaviour.

## Limits and pitfalls

- Native image closed-world assumption breaks dynamic features.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
