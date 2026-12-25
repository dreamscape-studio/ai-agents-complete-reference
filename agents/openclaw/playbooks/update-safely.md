# Update safely

[All OpenClaw playbooks](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Goal

Releases without overnight breakage.

## Before

1. Read release notes for your setup
2. Snapshot config and versions
3. Decide rollback trigger

## During

1. Update in a present window
2. Keep previous version installable
3. No other changes at the same time

## After

1. Health checks explained
2. Channel tests pass
3. Update log completed

## Checkpoint

Checkpoint: bind address and allowlists provably unchanged.
