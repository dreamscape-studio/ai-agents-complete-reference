# Competitor changes prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
Report competitor page/pricing changes since last run.

## Prompt (copy, replace brackets)

```text
Report competitor page/pricing changes since last run. Work on [machine name]. Steps: compare with stored snapshot; before/after values; date-stamped; cosmetic changes ignored. Save the result as [artifact name/format] with source values shown. Approval boundary: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
Every changed record appears in a change list (before, after, source) attached to the task. Refine in the task Chat, then consider Set as recurring only after a correct watched run.

## Copy-ready prompt

```text
Help me with competitor changes.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
