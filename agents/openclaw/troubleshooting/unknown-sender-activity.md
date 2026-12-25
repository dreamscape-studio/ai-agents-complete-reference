# Unknown sender activity

[All OpenClaw troubleshooting](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Symptom

Logs show senders or devices you do not recognise, on a self-hosted Gateway where you own configuration, updates
and hardening.

## Checks, in order

1. Preserve logs with timestamps
2. Check allowlists and paired devices immediately
3. Revoke anything unrecognised before investigating further
4. Review what the unknown access could have touched

## Escalate or stop when

Containment first; curiosity after revocation. Preserve logs and timestamps before changing settings, and never
fix a fault by widening network exposure or access in a hurry.
