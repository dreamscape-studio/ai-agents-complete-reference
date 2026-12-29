# Invoice batch entry prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
Enter this week's invoices as drafts with discrepancy stops.

## Prompt (copy, replace brackets)

```text
Enter this week's invoices as drafts with discrepancy stops. Work on [machine name]. Steps: extract vendor, number, total and due date per invoice; create draft entries only; queue mismatches; never pay. Save the result as [artifact name/format] with source values shown. Approval boundary: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Refine in the task Chat, then consider Set as recurring only after a correct watched run.

## Copy-ready prompt

```text
Help me with invoice batch entry.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
