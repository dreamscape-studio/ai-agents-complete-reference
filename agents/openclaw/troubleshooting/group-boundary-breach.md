# Group boundary breach

[All OpenClaw troubleshooting](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Symptom

Private material appeared in a group, on a self-hosted Gateway where you own configuration, updates
and hardening.

## Checks, in order

1. Revoke group scope immediately
2. Preserve the transcript as evidence
3. Find where the fact lived: memory, files, or another channel
4. Narrow grants and memory, not only prompts

## Escalate or stop when

Assume forwarded copies exist; plan disclosure accordingly. Preserve logs and timestamps before changing settings, and never
fix a fault by widening network exposure or access in a hurry.
