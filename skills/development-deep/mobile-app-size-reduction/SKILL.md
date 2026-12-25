---
name: mobile-app-size-reduction
description: "Use when: Mobile app download size hurts conversion."
license: MIT
---

# Mobile App Size Reduction

Category: mobile

## When to use

Mobile app download size hurts conversion. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Bundle analysis
- Assets
- Native libraries

## Steps

1. Analyse with Android App Bundle explorer or Xcode size report.
2. Ship AAB with split APKs per ABI and density.
3. Compress images to WebP/HEIC and remove unused assets.
4. Enable R8 shrinking and resource shrinking on Android.
5. Audit SDKs by size contribution; remove heavy duplicates.
6. Set size budget in CI failing on regression.

## Outputs

- Size-reduced build within budget.

## Limits and pitfalls

- On-demand modules complicate first-use experience.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
