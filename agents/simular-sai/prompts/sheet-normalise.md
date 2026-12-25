# Spreadsheet normalise prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
Normalise a sheet to a stated format rule.

## Prompt (copy, replace brackets)

```text
Normalise a sheet to a stated format rule. Work on [machine name]. Steps: copy before editing; standardise dates/names; flag duplicate keys; add an audit tab. Save the result as [artifact name/format] with source values shown. Approval boundary: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is your own Windows PC via BYOD when a logged-in desktop app or local network resource is required, with sensitive apps closed first.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
Every changed record appears in a change list (before, after, source) attached to the task. Refine in the task Chat, then consider Set as recurring only after a correct watched run.
