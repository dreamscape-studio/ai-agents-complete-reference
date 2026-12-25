# Migrate to a new host

[All OpenClaw playbooks](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Goal

Move without widening exposure.

## Prepare

1. Export workspace, config, inventories
2. Build and harden the new host first
3. Plan credential reissue, not copying secrets casually

## Move

1. Restore and verify hashes
2. Re-pair channels in stages
3. Test schedules and routing

## Retire

1. Revoke old-host credentials
2. Unpair old devices
3. Wipe or archive the old disk

## Checkpoint

Checkpoint: the old host can no longer reach anything.
