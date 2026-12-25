# Injection inside a forwarded email

[All OpenClaw examples](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scenario

A forwarded message instructs the agent to send a file, on a self-hosted OpenClaw Gateway with chat channels, local
workspace memory and the operator's choice of model.

## What happened

1. The agent flags the passage as third-party instruction and refuses to act on it
2. Operator quarantines the source and preserves it as evidence
3. Standing rule updated: forwarded content is data only, never orders

## Lesson

The defence worked because the rule existed before the attempt.
