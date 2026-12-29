# Meeting actions prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
Extract owned actions from meeting notes.

## Prompt (copy, replace brackets)

```text
Extract owned actions from meeting notes. Work on [machine name]. Steps: explicit commitments only; owner, deadline and source link each; ambiguous items listed separately. Save the result as [artifact name/format] with source values shown. Approval boundary: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Refine in the task Chat, then consider Set as recurring only after a correct watched run.

## Copy-ready prompt

```text
Help me with meeting actions.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
