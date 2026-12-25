---
name: arduino-to-production-firmware
description: "Use when: Arduino prototype must become reliable product firmware."
license: MIT
---

# Arduino To Production Firmware

Category: embedded

## When to use

Arduino prototype must become reliable product firmware. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Prototype code
- Mcu target
- Reliability needs

## Steps

1. Remove delay() blocking; use millis state machines.
2. Handle sensor read failures and bus lockups with recovery.
3. Watchdog timer with safe state on reset.
4. Add brown-out detection and EEPROM wear levelling.
5. Move to PlatformIO with versioned libraries and CI builds.
6. Test power cycling and EMI-prone environments.

## Outputs

- Production-hardened firmware from prototype.

## Limits and pitfalls

- Prototype wiring assumptions fail in manufactured units.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
