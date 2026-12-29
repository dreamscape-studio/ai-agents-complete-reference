# Judge local-model task fit

[All OpenClaw prompts](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Situation

Deciding what the local model may handle. Written for a self-hosted OpenClaw Gateway with chat channels,
local workspace memory, schedules and your choice of hosted or local model.

## Prompt

```text
Take these ten representative tasks. For each, judge whether the local model handled it correctly, where it failed, and whether failure would be obvious or silent. Recommend which task classes stay local and which move hosted.
```

## Watch out

Silent failure disqualifies a task class faster than slowness.

## Approval gate

Keep the gate explicit: sending in your name, spending, changing accounts or
widening access waits for your yes, and evidence you can check independently
closes the task.

## Copy-ready prompt

```text
Help me with local model task fit.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
