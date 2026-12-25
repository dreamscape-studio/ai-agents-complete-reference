# Split one agent into bounded roles

[All OpenClaw playbooks](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Goal

Separation by grants, not prompts.

## Design

1. Name jobs, workspaces, tools, budgets
2. One accountable approval route
3. No agent instructs another with your authority by default

## Build

1. Research read-only, operator write-capable
2. Channels routed per role
3. Fallbacks per role

## Verify

1. Boundary check prompt run
2. Overlap hunt completed
3. Spend per agent visible

## Checkpoint

Checkpoint: compromising the research agent reaches no sending tool.
