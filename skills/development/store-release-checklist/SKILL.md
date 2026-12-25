---
name: store-release-checklist
description: "Use when: App store submission fails on metadata, privacy, or build issues."
license: MIT
---

# Store Release Checklist

## When to use

App store submission fails on metadata, privacy, or build issues.

## Inputs

Store guidelines; build artifacts; privacy declarations.

## Steps

1. Verify signing, version codes, and target API levels
2. Complete privacy/data-safety declarations matching actual SDKs
3. Prepare screenshots, descriptions, review notes, demo account
4. Test release build, not only debug, on real device
5. Stage rollout with halt criteria defined

## Output

Submission-ready package with staged rollout plan.

## Quality checks

- Release build device-tested
- declarations match SDK behavior
- halt criteria set

## Limits

Privacy declarations guessed from memory cause rejections.
