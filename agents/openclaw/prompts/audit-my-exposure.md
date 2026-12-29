# Audit my Gateway exposure

[All OpenClaw prompts](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Situation

After install or any network change. Written for a self-hosted OpenClaw Gateway with chat channels,
local workspace memory, schedules and your choice of hosted or local model.

## Prompt

```text
List every way this Gateway can be reached: bind addresses, ports, proxy or overlay paths, paired devices and chat channels. For each, state who can reach it and what authentication stands in front. Flag anything reachable beyond my trusted network and stop before changing it; I will decide.
```

## Watch out

Verify the socket listing yourself; an agent summary is not a port scan.

## Approval gate

Keep the gate explicit: sending in your name, spending, changing accounts or
widening access waits for your yes, and evidence you can check independently
closes the task.

## Copy-ready prompt

```text
Help me with audit my exposure.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
