---
name: micropython-iot-device
description: "Use when: MicroPython device firmware rapid development."
license: MIT
---

# MicroPython IoT Device

Category: embedded

## When to use

MicroPython device firmware rapid development. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Board esp32/rp2040
- Sensors
- Connectivity

## Steps

1. Freeze modules into firmware for memory constrained boards.
2. uasyncio tasks for concurrent sensor and network handling.
3. Watchdog and safe mode recovery on boot loops.
4. OTA via webrepl or custom update with verification.
5. Deep sleep power management wake sources configured.
6. Test heap fragmentation long-running uptime.

## Outputs

- MicroPython IoT device reliable uptime.

## Limits and pitfalls

- MicroPython performance limits signal processing ambitions.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
