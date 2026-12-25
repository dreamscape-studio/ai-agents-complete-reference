---
name: ios-dependency-injection-composition
description: "Use when: iOS app dependency wiring without service locator mess."
license: MIT
---

# iOS Dependency Injection Composition

Category: platforms

## When to use

iOS app dependency wiring without service locator mess. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Modules
- Services
- Testing needs

## Steps

1. Composition root at app launch constructing graph.
2. Protocol-based dependencies injected via initialisers.
3. Factory pattern or swift-dependencies for SwiftUI previews.
4. Mock dependencies for previews and unit tests.
5. Avoid singletons except truly global stateless services.
6. Environment values for cross-cutting SwiftUI dependencies.

## Outputs

- Explicit DI composition root.

## Limits and pitfalls

- DI frameworks magic obscures graph errors until runtime.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
