---
name: swiftui-state-ownership
description: "Use when: SwiftUI views reset state or fail to update."
license: MIT
---

# SwiftUI State Ownership

Category: languages

## When to use

SwiftUI views reset state or fail to update. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- View hierarchy
- Observable models
- Navigation

## Steps

1. Use @State for view-local, @StateObject for owned models, @ObservedObject for passed-in.
2. Adopt @Observable macro on iOS 17+ to cut invalidation scope.
3. Keep identity stable with ForEach ids from data, not indices.
4. Move business logic out of view bodies into view models.
5. Profile with Instruments SwiftUI template for body recomputation.
6. Test state restoration with scene storage where needed.

## Outputs

- Correct state ownership with minimal re-renders.

## Limits and pitfalls

- StateObject in child views recreated by parent identity changes loses state.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
