# Gateway unreachable remotely

[All OpenClaw troubleshooting](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Symptom

Control UI works at home, not away, on a self-hosted Gateway where you own configuration, updates
and hardening.

## Checks, in order

1. Test whether the proxy or overlay path is up
2. Check certificate expiry before bypassing any warning
3. Confirm the Gateway still binds where the proxy expects
4. Verify firewall scope still matches the access path

## Escalate or stop when

Never fix remote access by widening exposure in a hurry. Preserve logs and timestamps before changing settings, and never
fix a fault by widening network exposure or access in a hurry.
