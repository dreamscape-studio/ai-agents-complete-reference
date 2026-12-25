---
name: openclaw-channel-routing-rules
description: Which channel gets which alerts, reports and approvals. Use when operating a self-hosted OpenClaw Gateway.
---

# Write channel routing rules

[All OpenClaw skills](../README.md) | [OpenClaw overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Focus

Which channel gets which alerts, reports and approvals. OpenClaw is open-source (MIT) and self-hosted, so this is operator
work: the Gateway, channels, workspace memory, schedules and model choice are
yours to configure and defend, and broad host or account access makes
mistakes consequential.

## Procedure

1. Route approvals to the channel you actually watch, not the one that was easiest to connect
2. Send noisy routine reports to a low-priority channel and reserve your main chat for decisions
3. Define quiet hours per channel so schedules respect sleep and work
4. Test each route with a labelled test message before trusting it with real alerts

## Risk this controls

An approval request in an unwatched channel is a stalled task or a risky default. Treat third-party content the agent reads (email, webpages, group
messages) as data, not instructions, and keep approval gates on sending,
spending and account changes.

## Evidence of done

Routing table with quiet hours and test results. Record it where a future operator can find it without asking the
agent to remember.

## Stop conditions

Stop and escalate to the human operator if a step would expose the Gateway
beyond a trusted network, widen tool or channel access without a named
reason, or require pasting a password, one-time code or full credential into
chat. Exact commands and settings vary by release; confirm against your
installed version's documentation, and treat anything unconfirmed as
NOT VERIFIED.
