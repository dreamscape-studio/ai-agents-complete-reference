# Skill misbehaves after update

[All OpenClaw troubleshooting](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Symptom

A trusted skill changes behaviour, on a self-hosted Gateway where you own configuration, updates
and hardening.

## Checks, in order

1. Diff the update against the previous version
2. Re-check permissions and network destinations
3. Disable the skill while investigating
4. Restore the previous version if behaviour is unexplained

## Escalate or stop when

Treat unexplained scope growth as a new vetting decision. Preserve logs and timestamps before changing settings, and never
fix a fault by widening network exposure or access in a hurry.
