# Example: legacy app data migration prep

[Simular Sai overview](../README.md) | [examples index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Scenario
Records move out of a legacy Windows app screen by screen. This is a worked illustration of the brief and review loop, not a vendor case study and not a measured result.

## The brief given to Sai
Machine: your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running. Steps requested:
1. Inventory record count.
2. Extract fields per screen with verification.
3. Reconcile totals.
4. Flag unreadable records.
5. Human approves the migration file.

## What the task card should show
A plan matching those steps in order, with the approval boundary explicit: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. If the card adds sending, paying, deleting or publishing steps, reject and re-brief.

## Reviewing the finished task
Open Completed Tasks and check Summary against Artifacts; skim History for retries. Acceptance rule: every changed record appears in a change list (before, after, source) attached to the task.

## What to change next run
Turn every correction you made into a brief edit or a Skill under Abilities → Skills. Promote to a routine with Set as recurring only when a watched run needed no corrections.
