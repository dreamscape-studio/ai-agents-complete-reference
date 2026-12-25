# Backup readiness

[All OpenClaw rubrics](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Criterion

Whether recovery is proven, for a self-hosted OpenClaw install where the operator owns
configuration, backups and hardening.

| Level | Descriptor | Evidence |
|---|---|---|
| Hopeful | Copies exist, never verified | Manifest and hash verification results |
| Verified | Manifests checked, one copy offline or separate-account | Verification log with mismatches resolved |
| Drilled | Restore rebuilt a working agent in throwaway ground, timed | Drill report with channel and memory tests |

## Evidence to collect

Manifest, verification log, drill report with duration.
