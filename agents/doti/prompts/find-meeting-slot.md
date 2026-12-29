# Find a Meeting Slot — Doti prompt

[All Doti prompts](README.md) | [Doti overview](../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original prompt; replace bracketed parts.

## Use
Calendar connected; approval before invite.

## Text this
> Find [duration] with [name] during [date range], inside my working hours [hours, time zone]. Show me the best two options and wait for my OK before sending any invite. Confirm the attendee email you will use.

## Expected back
Two options, no invite sent yet.

## Caution
Verify attendee address character by character.

## Copy-ready prompt

```text
Help me with find meeting slot.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
