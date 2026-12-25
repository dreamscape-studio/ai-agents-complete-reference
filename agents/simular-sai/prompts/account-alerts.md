# Account alerts prompt

[Simular Sai overview](../README.md) | [prompts index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Use case
Check business accounts for alerts and expiries.

## Prompt (copy, replace brackets)

```text
Check business accounts for alerts and expiries. Work on [machine name]. Steps: read-only consoles; renewals and billing status recorded; change no settings. Save the result as [artifact name/format] with source values shown. Approval boundary: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status. If anything is blocked or ambiguous, stop that item and put the exact blocker in Sai Needs You instead of guessing.
```

## Before you send it
- Confirm the named machine is its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work.
- Replace every bracket; an unnamed source or destination is the top cause of a wrong task card.
- Read the task card Sai returns and reject any step you did not ask for.

## Reviewing the result
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Refine in the task Chat, then consider Set as recurring only after a correct watched run.
