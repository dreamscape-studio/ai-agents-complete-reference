# Monday report rebuild prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
Rebuild the Monday report from last week's sources in the same layout.

## Prompt (copy, replace brackets)

```text
Rebuild the Monday report from last week's sources in the same layout. Work on [machine name]. Steps: pull each named metric for the stated week; show source values in a separate tab; flag moves beyond the threshold; save as draft and do not send. Save the result as [artifact name/format] with source values shown. Approval boundary: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
Every changed record appears in a change list (before, after, source) attached to the task. Refine in the task Chat, then consider Set as recurring only after a correct watched run.

## Copy-ready prompt

```text
Help me with monday report rebuild.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
