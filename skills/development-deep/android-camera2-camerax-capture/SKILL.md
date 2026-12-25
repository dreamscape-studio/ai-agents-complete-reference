---
name: android-camera2-camerax-capture
description: "Use when: Android camera capture quality and lifecycle."
license: MIT
---

# Android Camera2 Camerax Capture

Category: mobile

## When to use

Android camera capture quality and lifecycle. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Use cases photo/video/analysis
- Devices

## Steps

1. CameraX use cases Preview ImageCapture ImageAnalysis bound to lifecycle.
2. Resolution selector matched to processing needs.
3. Image analysis backpressure strategy keep only latest.
4. Handle rotation EXIF and front camera mirroring.
5. Permission rationale flow and limited photo access handling.
6. Test on diverse OEM devices camera quirks.

## Outputs

- CameraX capture pipeline device-tested.

## Limits and pitfalls

- OEM camera HAL bugs require device lab coverage.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
