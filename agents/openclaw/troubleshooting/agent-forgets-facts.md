# Agent forgets or contradicts facts

[All OpenClaw troubleshooting](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Symptom

Memory answers drift between sessions, on a self-hosted Gateway where you own configuration, updates
and hardening.

## Checks, in order

1. Search workspace for duplicated facts with different dates
2. Check which file the agent quotes and when it changed
3. Confirm standing rules live in a file, not only chat history
4. Prune expired facts at the source

## Escalate or stop when

Contradiction usually means duplication, not model failure. Preserve logs and timestamps before changing settings, and never
fix a fault by widening network exposure or access in a hurry.
