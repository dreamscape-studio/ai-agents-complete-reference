# Model cost spike

[All OpenClaw troubleshooting](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Symptom

Spend jumps without new work, on a self-hosted Gateway where you own configuration, updates
and hardening.

## Checks, in order

1. Reconcile usage against schedules and channel activity
2. Hunt retry loops and out-of-hours activity
3. Check fallback chain for silent premium-model use
4. Review watch rate caps

## Escalate or stop when

Unexplained out-of-hours usage is also a security investigation. Preserve logs and timestamps before changing settings, and never
fix a fault by widening network exposure or access in a hurry.
