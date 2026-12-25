# Local model too slow or truncating

[All OpenClaw troubleshooting](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Symptom

Tasks stall or lose context on the local model, on a self-hosted Gateway where you own configuration, updates
and hardening.

## Checks, in order

1. Measure memory: weights, context cache, Gateway and browser together
2. Test the longest real task, not a greeting
3. Split marathon tasks at checkpoint notes
4. Route silent-failure task classes hosted

## Escalate or stop when

Slowness is tolerable; silent truncation is not. Preserve logs and timestamps before changing settings, and never
fix a fault by widening network exposure or access in a hurry.
