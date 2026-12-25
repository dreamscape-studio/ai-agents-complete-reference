# API handoff brief prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
Brief a Sai API task from code with structured output.

## Prompt (copy, replace brackets)

```text
Brief a Sai API task from code with structured output. Work on [machine name]. Steps: payload, machine and approval callback defined; output schema stated; keys kept out of prompts. Save the result as [artifact name/format] with source values shown. Approval boundary: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
Completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. Refine in the task Chat, then consider Set as recurring only after a correct watched run.
