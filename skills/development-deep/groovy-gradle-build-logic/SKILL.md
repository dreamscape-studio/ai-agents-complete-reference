---
name: groovy-gradle-build-logic
description: "Use when: Gradle Groovy build scripts hide logic and break upgrades."
license: MIT
---

# Groovy Gradle Build Logic

Category: languages

## When to use

Gradle Groovy build scripts hide logic and break upgrades. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Gradle version
- Plugins
- Multi-project layout

## Steps

1. Move shared logic to convention plugins in buildSrc.
2. Replace deprecated configurations compile with implementation.
3. Use version catalogs gradle/libs.versions.toml for dependencies.
4. Enable configuration cache and fix incompatible tasks.
5. Run gradle --scan to find slow or up-to-date-breaking tasks.
6. Convert critical scripts to Kotlin DSL incrementally if team prefers.

## Outputs

- Maintainable Gradle build with convention plugins.

## Limits and pitfalls

- Build logic in every subproject duplicates fixes forever.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
