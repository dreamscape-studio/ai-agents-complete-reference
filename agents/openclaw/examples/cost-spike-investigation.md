# Investigating a cost spike

[All OpenClaw examples](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scenario

The model bill doubles in a month with no new projects, on a self-hosted OpenClaw Gateway with chat channels, local
workspace memory and the operator's choice of model.

## What happened

1. Usage review ties the spike to a watch job retrying every few minutes
2. Schedule table gains a failure rule and rate cap
3. Next bill returns to baseline; the routine keeps its value at a tenth of the cost

## Lesson

Loops spend quietly; failure rules are cost controls.
