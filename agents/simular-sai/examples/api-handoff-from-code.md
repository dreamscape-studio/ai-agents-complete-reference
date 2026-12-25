# Example: API handoff from code

[Simular Sai overview](../README.md) | [examples index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Scenario
A backend job delegates a no-API portal step to the Sai API. This is a worked illustration of the brief and review loop, not a vendor case study and not a measured result.

## The brief given to Sai
Machine: a dedicated cloud Windows computer, so the run continues with your laptop closed and its sessions stay isolated from your personal desktop. Steps requested:
1. Create API key stored in secrets manager.
2. Send task with structured output schema.
3. Handle approval callback.
4. Poll events to completion.
5. Log usage cost.

## What the task card should show
A plan matching those steps in order, with the approval boundary explicit: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status. If the card adds sending, paying, deleting or publishing steps, reject and re-brief.

## Reviewing the finished task
Open Completed Tasks and check Summary against Artifacts; skim History for retries. Acceptance rule: the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.

## What to change next run
Turn every correction you made into a brief edit or a Skill under Abilities → Skills. Promote to a routine with Set as recurring only when a watched run needed no corrections.
