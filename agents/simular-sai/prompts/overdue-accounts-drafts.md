# Overdue accounts draft prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
List overdue accounts and draft reminders.

## Prompt (copy, replace brackets)

```text
List overdue accounts and draft reminders. Work on [machine name]. Steps: bucket by days overdue; draft one reminder per account; flag disputes; send nothing. Save the result as [artifact name/format] with source values shown. Approval boundary: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is your own Windows PC via BYOD when a logged-in desktop app or local network resource is required, with sensitive apps closed first.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
Completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. Refine in the task Chat, then consider Set as recurring only after a correct watched run.

## Copy-ready prompt

```text
Help me with overdue accounts drafts.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
