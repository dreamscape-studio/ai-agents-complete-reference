# Schedules not running

[All OpenClaw troubleshooting](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Symptom

Recurring jobs stopped without errors you noticed, on a self-hosted Gateway where you own configuration, updates
and hardening.

## Checks, in order

1. Confirm host power, sleep settings and clock/timezone
2. List schedules and their last run and failure rule
3. Check model availability and cost ceiling blocks
4. Look for overlapping jobs starving each other

## Escalate or stop when

Add an owner-visible failure report so silence becomes a signal. Preserve logs and timestamps before changing settings, and never
fix a fault by widening network exposure or access in a hurry.
