# Backup verification fails

[All OpenClaw troubleshooting](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Symptom

Hashes mismatch or manifest incomplete, on a self-hosted Gateway where you own configuration, updates
and hardening.

## Checks, in order

1. Identify which paths mismatch and when they changed
2. Take a fresh backup and verify it before deleting anything
3. Check disk health and backup destination integrity
4. Re-run a restore drill from the fresh backup

## Escalate or stop when

Do not overwrite the last known-good backup during investigation. Preserve logs and timestamps before changing settings, and never
fix a fault by widening network exposure or access in a hurry.
