# Hunt this month's cost anomaly

[All OpenClaw prompts](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Situation

A bill that does not match expectations. Written for a self-hosted OpenClaw Gateway with chat channels,
local workspace memory, schedules and your choice of hosted or local model.

## Prompt

```text
Compare this period's model usage with my schedules and channel activity. Identify the top cost-driving routines, any usage at hours I am inactive, and any loop-like repetition. Explain each anomaly or mark it unexplained; do not change schedules yet.
```

## Watch out

Unexplained out-of-hours usage is a security question too.

## Approval gate

Keep the gate explicit: sending in your name, spending, changing accounts or
widening access waits for your yes, and evidence you can check independently
closes the task.

## Copy-ready prompt

```text
Help me with cost anomaly hunt.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
