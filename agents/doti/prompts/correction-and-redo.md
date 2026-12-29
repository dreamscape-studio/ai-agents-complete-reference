# Correction and Redo — Doti prompt

[All Doti prompts](README.md) | [Doti overview](../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original prompt; replace bracketed parts.

## Use
Fix a wrong fact and its consequences.

## Text this
> That was wrong: [error]. Correct fact: [fact]. Forget the old, remember the new, confirm both, and redo [task] with the correction. Tell me if anything already sent or booked used the wrong fact.

## Expected back
Confirmation plus impact check.

## Caution
Already-executed actions may need provider-level fixes.

## Copy-ready prompt

```text
Help me with correction and redo.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
