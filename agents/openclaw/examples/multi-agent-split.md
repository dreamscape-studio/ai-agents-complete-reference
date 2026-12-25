# Splitting research from operations

[All OpenClaw examples](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scenario

One broad agent becomes two bounded ones, on a self-hosted OpenClaw Gateway with chat channels, local
workspace memory and the operator's choice of model.

## What happened

1. Research agent: browser and read-only workspace, no shell, no sending
2. Operator agent: files and schedules, approvals routed to the human
3. Budgets split so research cannot consume the month

## Lesson

Separation by grants beats separation by instructions.
