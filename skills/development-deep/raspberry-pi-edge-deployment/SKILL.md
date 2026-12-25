---
name: raspberry-pi-edge-deployment
description: "Use when: Raspberry Pi edge deployment reliability."
license: MIT
---

# Raspberry Pi Edge Deployment

Category: platforms

## When to use

Raspberry Pi edge deployment reliability. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Os image
- App runtime
- Network
- Storage wear

## Steps

1. Use Raspberry Pi OS Lite with read-only root overlay where possible.
2. Log to RAM tmpfs to reduce SD card wear.
3. Watchdog and auto-restart service via systemd.
4. OTA updates with rollback image partition strategy.
5. Monitor temperature and throttling via vcgencmd.
6. Provision devices with cloud-init or custom image baking.

## Outputs

- Reliable Pi fleet deployment with wear management.

## Limits and pitfalls

- SD cards fail; industrial storage or eMMC for serious deployments.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
