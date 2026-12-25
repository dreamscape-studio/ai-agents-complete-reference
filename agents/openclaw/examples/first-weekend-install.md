# First weekend: local-only install

[All OpenClaw examples](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scenario

A spare mini-PC becomes the Gateway host, on a self-hosted OpenClaw Gateway with chat channels, local
workspace memory and the operator's choice of model.

## What happened

1. Install under a dedicated OS account with the Gateway bound to loopback only
2. Connect one channel, allowlisted to the operator alone
3. Ask the agent to inventory its access and compare with the grant log
4. Take the first backup with a hash manifest before connecting anything else

## Lesson

Local-only first turns early mistakes into private lessons instead of exposure.
