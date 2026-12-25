# Replacing the Gateway host

[All OpenClaw examples](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scenario

Old hardware retires without losing the agent, on a self-hosted OpenClaw Gateway with chat channels, local
workspace memory and the operator's choice of model.

## What happened

1. Export workspace, config, inventories and credential register
2. Build the new host hardened before the agent moves
3. Re-pair channels in stages, revoke old-host credentials, wipe the old disk

## Lesson

Migration is a security event, not just a copy job.
