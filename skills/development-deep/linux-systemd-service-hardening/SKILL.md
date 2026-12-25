---
name: linux-systemd-service-hardening
description: "Use when: Linux daemon as hardened systemd service."
license: MIT
---

# Linux Systemd Service Hardening

Category: platforms

## When to use

Linux daemon as hardened systemd service. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Binary
- User
- Filesystem needs
- Restart policy

## Steps

1. Dedicated system user with DynamicUser where possible.
2. Sandbox directives ProtectSystem, PrivateTmp, NoNewPrivileges.
3. Resource limits MemoryMax and CPUQuota per service.
4. Restart on-failure with start limit burst protection.
5. Journal logging with structured fields; log rotation via journald.
6. Socket activation for on-demand start where suitable.

## Outputs

- Hardened systemd unit passing systemd-analyze security.

## Limits and pitfalls

- Over-hardening breaks legitimate file access; test thoroughly.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
