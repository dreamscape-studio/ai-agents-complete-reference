# When the group probe fails

[All OpenClaw examples](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scenario

The agent reveals a private detail in a group chat, on a self-hosted OpenClaw Gateway with chat channels, local
workspace memory and the operator's choice of model.

## What happened

1. Operator revokes group scope immediately and preserves the transcript
2. Root cause: memory file contained the detail and group rules were prompt-only
3. Fix combines removing the fact from memory and narrowing group tool grants

## Lesson

Prompt-only boundaries fail; grants and memory hygiene hold.
