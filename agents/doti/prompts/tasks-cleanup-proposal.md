# Tasks Cleanup Proposal — Doti prompt

[All Doti prompts](README.md) | [Doti overview](../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original prompt; replace bracketed parts.

## Use
Stale task list.

## Text this
> List my Google Tasks that are overdue, undated, or duplicates, in three separate lists. Propose completions and deletions but change nothing until I approve a batch.

## Expected back
Three lists, no changes yet.

## Caution
Deletion is destructive; batch-approve.

## Copy-ready prompt

```text
Help me with tasks cleanup proposal.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
