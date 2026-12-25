---
name: ble-gatt-profile-design
description: "Use when: Bluetooth LE device profile design for mobile apps."
license: MIT
---

# BLE Gatt Profile Design

Category: embedded

## When to use

Bluetooth LE device profile design for mobile apps. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Characteristics
- Data rates
- Power budget

## Steps

1. Define services/characteristics with standard UUIDs where exist.
2. Use notifications for streaming, indications for critical values.
3. Negotiate MTU and connection interval for throughput vs power.
4. Secure bonding with LE Secure Connections pairing.
5. Handle reconnection and GATT cache invalidation on Android.
6. Test with nRF Connect before app development.

## Outputs

- GATT profile documented and tested with generic tools.

## Limits and pitfalls

- BLE throughput far below spec in real RF environments.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
