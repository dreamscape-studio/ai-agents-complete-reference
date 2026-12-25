---
name: swift-package-library-design
description: "Use when: Swift library API design for public consumption."
license: MIT
---

# Swift Package Library Design

Category: languages

## When to use

Swift library API design for public consumption. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Api surface
- Platforms
- Versioning

## Steps

1. Semantic versioning with deprecation cycle before removal.
2. Access control minimal public surface; internal by default.
3. DocC documentation with tutorials and symbol docs.
4. Platform availability annotations per API.
5. Binary size and dependency count kept lean.
6. CI matrix Swift versions and platforms.

## Outputs

- Public Swift package with DocC docs.

## Limits and pitfalls

- Source compatibility breaks strand consumers on old versions.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
