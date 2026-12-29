# CRM dedupe proposal prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
Propose CRM duplicate merges without applying them.

## Prompt (copy, replace brackets)

```text
Propose CRM duplicate merges without applying them. Work on [machine name]. Steps: group likely duplicates; show keep/merge recommendation with evidence; apply nothing. Save the result as [artifact name/format] with source values shown. Approval boundary: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Refine in the task Chat, then consider Set as recurring only after a correct watched run.

## Copy-ready prompt

```text
Help me with crm dedupe proposal.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
