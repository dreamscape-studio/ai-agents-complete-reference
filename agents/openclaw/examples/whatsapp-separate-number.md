# WhatsApp on a separate number

[All OpenClaw examples](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scenario

The operator refuses to blur personal and agent identity, on a self-hosted OpenClaw Gateway with chat channels, local
workspace memory and the operator's choice of model.

## What happened

1. Provision a separate number and tell contacts which number is the agent
2. Allowlist senders before announcing it anywhere
3. Keep a family bypass route that never touches the agent

## Lesson

Identity separation prevents the worst misunderstanding: thinking the agent is you.
