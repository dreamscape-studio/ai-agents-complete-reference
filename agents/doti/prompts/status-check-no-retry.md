# Status Check, No Retry — Doti prompt

[All Doti prompts](README.md) | [Doti overview](../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original prompt; replace bracketed parts.

## Use
Task seemed to fail mid-action.

## Text this
> Do not retry yet. Tell me the exact status of [task]: what executed, what did not, and any confirmation numbers. I will check the destination myself before we decide next steps.

## Expected back
Status with identifiers.

## Caution
Retries can duplicate external actions.

## Copy-ready prompt

```text
Help me with status check no retry.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
