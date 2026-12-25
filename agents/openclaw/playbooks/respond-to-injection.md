# Respond to suspected injection

[All OpenClaw playbooks](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Goal

Third-party content tried to steer the agent.

## Contain

1. Stop the task
2. Revoke the access it tried to reach
3. Quarantine and preserve the source

## Assess

1. Quote the suspicious passages
2. Check what else the same access touched
3. Separate acted-on from merely attempted

## Harden

1. Update standing rules
2. Rotate anything targeted
3. Record the incident note

## Checkpoint

Checkpoint: the same content arriving again would be flagged, not followed.
