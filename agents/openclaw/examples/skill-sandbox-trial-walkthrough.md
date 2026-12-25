# Sandbox trial of a summariser skill

[All OpenClaw examples](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Scenario

A popular skill asks for shell access it should not need, on a self-hosted OpenClaw Gateway with chat channels, local
workspace memory and the operator's choice of model.

## What happened

1. Vetting flags the mismatch between stated purpose and requested tools
2. Trial runs in a throwaway workspace with invented files
3. Observed behaviour confirms no shell need; install proceeds with the narrow grant

## Lesson

The permission mismatch was the finding, before any code ran.
