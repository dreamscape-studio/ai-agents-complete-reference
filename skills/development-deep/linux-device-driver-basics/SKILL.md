---
name: linux-device-driver-basics
description: "Use when: Custom hardware needs Linux kernel driver."
license: MIT
---

# Linux Device Driver Basics

Category: embedded

## When to use

Custom hardware needs Linux kernel driver. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Hardware interface
- Kernel version
- Device tree

## Steps

1. Describe hardware in device tree with compatible string.
2. Use platform driver probe/remove lifecycle correctly.
3. Map registers with devm_ioremap_resource managed cleanup.
4. Handle interrupts with threaded IRQ for slow work.
5. Expose userspace via misc device or IIO subsystem appropriately.
6. Test with lockdep and KASAN enabled kernel builds.

## Outputs

- Working driver with managed resources.

## Limits and pitfalls

- Kernel API changes per version; target LTS kernels.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
