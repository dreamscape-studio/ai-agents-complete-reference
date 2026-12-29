# Inbox digest prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
Digest today's inbox into decisions, replies owed and noise.

## Prompt (copy, replace brackets)

```text
Digest today's inbox into decisions, replies owed and noise. Work on [machine name]. Steps: group by sender/topic; draft replies for the owed set; surface money/deadline/complaint mail first; send and delete nothing. Save the result as [artifact name/format] with source values shown. Approval boundary: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is a cloud Linux computer if every app in the chain has a Linux/browser path, otherwise cloud Windows — decide from the app list, not habit.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Refine in the task Chat, then consider Set as recurring only after a correct watched run.

## Copy-ready prompt

```text
Help me with inbox zero digest.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
