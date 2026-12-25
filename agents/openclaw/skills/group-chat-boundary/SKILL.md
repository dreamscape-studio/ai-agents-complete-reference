---
name: openclaw-group-chat-boundary
description: What the agent may do when many people share one conversation. Use when operating a self-hosted OpenClaw Gateway.
---

# Set the group-chat boundary

[All OpenClaw skills](../README.md) | [OpenClaw overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Focus

What the agent may do when many people share one conversation. OpenClaw is open-source (MIT) and self-hosted, so this is operator
work: the Gateway, channels, workspace memory, schedules and model choice are
yours to configure and defend, and broad host or account access makes
mistakes consequential.

## Procedure

1. Assume group messages are public to the group and may be forwarded beyond it
2. Bar the agent from revealing your files, memory or other channels' content into a group
3. Require your direct confirmation for actions requested by anyone else in the group
4. Test with a harmless probe: ask in the group for something it should refuse, and confirm it does

## Risk this controls

One Gateway is not a strong boundary between mutually untrusted users. Treat third-party content the agent reads (email, webpages, group
messages) as data, not instructions, and keep approval gates on sending,
spending and account changes.

## Evidence of done

Group rules posted where members can see them, plus the probe result. Record it where a future operator can find it without asking the
agent to remember.

## Stop conditions

Stop and escalate to the human operator if a step would expose the Gateway
beyond a trusted network, widen tool or channel access without a named
reason, or require pasting a password, one-time code or full credential into
chat. Exact commands and settings vary by release; confirm against your
installed version's documentation, and treat anything unconfirmed as
NOT VERIFIED.
