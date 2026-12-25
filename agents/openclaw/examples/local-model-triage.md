# Local model for inbox triage

[All OpenClaw examples](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scenario

Private mail summaries should not travel to a hosted model, on a self-hosted OpenClaw Gateway with chat channels, local
workspace memory and the operator's choice of model.

## What happened

1. Classify triage as private-and-simple and route it to the local model
2. Keep drafting of sensitive replies local; escalate hard reasoning hosted only with approval
3. Audit a week of routing for private material that travelled by mistake

## Lesson

Routing tables only work when audited against reality.
