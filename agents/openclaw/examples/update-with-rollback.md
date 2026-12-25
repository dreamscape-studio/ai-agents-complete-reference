# Update, break, roll back

[All OpenClaw examples](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scenario

A release changes channel behaviour overnight, on a self-hosted OpenClaw Gateway with chat channels, local
workspace memory and the operator's choice of model.

## What happened

1. Snapshot config and versions before updating in a planned window
2. Post-update verification fails one channel test
3. Rollback to the pinned version restores service; the update waits for a fix

## Lesson

Rollback rehearsed in calm weather is a procedure, not a panic.
