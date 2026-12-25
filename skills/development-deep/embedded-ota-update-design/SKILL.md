---
name: embedded-ota-update-design
description: "Use when: Device firmware updates must not brick units."
license: MIT
---

# Embedded OTA Update Design

Category: embedded

## When to use

Device firmware updates must not brick units. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Bootloader
- Flash layout
- Connectivity

## Steps

1. Dual-bank A/B partitions with fallback to previous image.
2. Sign firmware and verify signature in bootloader.
3. Resume interrupted downloads with range requests.
4. Stage rollout percentages with health telemetry gates.
5. Anti-rollback counters prevent downgrade attacks.
6. Test power loss at every update stage.

## Outputs

- Brick-proof OTA with signed A/B images.

## Limits and pitfalls

- Bootloader bugs are unfixable remotely; test exhaustively.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
