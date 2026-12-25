---
name: vr-interaction-comfort
description: "Use when: VR experience causes motion sickness in testers."
license: MIT
---

# Vr Interaction Comfort

Category: game

## When to use

VR experience causes motion sickness in testers. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Locomotion method
- Frame rate
- Comfort options

## Steps

1. Maintain native refresh frame rate; reprojection is fallback.
2. Offer teleport and snap turning as comfort defaults.
3. Keep horizon stable; avoid camera roll and acceleration.
4. Vignette during smooth locomotion reduces discomfort.
5. Test with diverse users including motion-sensitive testers.
6. Provide seated mode and height calibration.

## Outputs

- Comfort-tested VR locomotion options.

## Limits and pitfalls

- Comfort varies; options matter more than one perfect scheme.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
