# Harden for remote access

[All OpenClaw playbooks](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Goal

Phone access without raw exposure.

## Decide

1. State the real need
2. Choose proxy or overlay
3. Write the revocation step

## Build

1. Gateway stays on loopback
2. TLS with calendared expiry
3. Firewall scoped to the access path

## Prove

1. Test from outside the network
2. Rehearse revoking access
3. Record the decision and dates

## Checkpoint

Checkpoint: revocation takes minutes and you have done it once.
