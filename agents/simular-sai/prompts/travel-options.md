# Travel options prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
Compare travel options into an itinerary draft.

## Prompt (copy, replace brackets)

```text
Compare travel options into an itinerary draft. Work on [machine name]. Steps: stated dates/constraints; total price and times tabled; book nothing. Save the result as [artifact name/format] with source values shown. Approval boundary: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Refine in the task Chat, then consider Set as recurring only after a correct watched run.

## Copy-ready prompt

```text
Help me with travel options.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
