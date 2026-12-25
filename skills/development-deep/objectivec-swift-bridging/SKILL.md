---
name: objectivec-swift-bridging
description: "Use when: Mixing Objective-C and Swift in one app target."
license: MIT
---

# Objective-C Swift Bridging

Category: languages

## When to use

Mixing Objective-C and Swift in one app target. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Bridging header
- Nullability annotations
- Module map

## Steps

1. Add NS_ASSUME_NONNULL regions and annotate exceptions.
2. Expose Swift to ObjC only with @objc where required.
3. Avoid retain cycles in blocks capturing self strongly.
4. Use lightweight generics in ObjC collections for Swift typing.
5. Test both directions of bridging with unit tests.
6. Reduce bridging surface as files migrate to Swift.

## Outputs

- Typed, cycle-free ObjC-Swift boundary.

## Limits and pitfalls

- Unannotated ObjC APIs import as implicitly unwrapped optionals.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
