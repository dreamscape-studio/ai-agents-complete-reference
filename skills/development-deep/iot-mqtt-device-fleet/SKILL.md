---
name: iot-mqtt-device-fleet
description: "Use when: IoT fleet messaging at scale with unreliable networks."
license: MIT
---

# IoT Mqtt Device Fleet

Category: embedded

## When to use

IoT fleet messaging at scale with unreliable networks. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Device count
- Message rates
- Broker choice

## Steps

1. Use MQTT QoS 1 for commands, QoS 0 for frequent telemetry.
2. Unique client IDs and per-device certificates for auth.
3. Last Will messages for unexpected disconnect detection.
4. Topic design with device ID prefix for ACL enforcement.
5. Retained messages for device shadow state.
6. Load test broker connections and reconnect storms.

## Outputs

- Fleet MQTT with per-device identity.

## Limits and pitfalls

- Shared credentials across fleet compromise all devices at once.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
