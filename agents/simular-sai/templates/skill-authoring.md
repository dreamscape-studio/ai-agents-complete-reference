# Skill authoring template

[Simular Sai overview](../README.md) | [templates index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Purpose
Write a reusable Skill for Abilities → Skills.

## Template (copy and complete)

```text
Title / owner / date:
Machine (cloud Windows/Linux or BYOD, named by trust zone):
Outcome in one sentence:
Sources (exact apps, portals, folders, labels):
Destination and format:
Work steps:
- Trigger
- Inputs
- Step sequence
- Format/rules
- Approval boundary
- Failure behaviour
- Examples of correct output
Rules (dedupe, naming, thresholds, verified vs unverified):
Approval boundary: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram
If blocked: queue in Sai Needs You with [exact information to include]
Evidence required: every changed record appears in a change list (before, after, source) attached to the task
Cadence: one-off first; recurring only after a correct watched run
Credit budget per run / alert threshold:
```

## Filling guidance
Write a reusable Skill for Abilities → Skills. The fields that decide success are machine, sources, destination and approval boundary — complete those before debating wording. Keep one outcome per template instance; parallel outcomes get parallel tasks on separate machines where trust zones differ.

## Fill-in template

| Field | Your entry |
|---|---|
| Task | skill authoring |
| Goal in one sentence |  |
| Deadline |  |
| Budget / time ceiling |  |
| Inputs provided |  |
| Must never happen without my yes |  |
| Evidence of done |  |
| Review date and owner |  |
