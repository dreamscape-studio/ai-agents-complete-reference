# Channel went silent

[All OpenClaw troubleshooting](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Symptom

No replies on a previously working chat channel, on a self-hosted Gateway where you own configuration, updates
and hardening.

## Checks, in order

1. Check the Gateway is running and health checks pass
2. Confirm pairing or session state for that channel
3. Send a test from an allowlisted account in a private chat
4. Check whether an update changed channel behaviour

## Escalate or stop when

If pairing state is unclear, disconnect and reconnect deliberately rather than poking settings at random. Preserve logs and timestamps before changing settings, and never
fix a fault by widening network exposure or access in a hurry.
