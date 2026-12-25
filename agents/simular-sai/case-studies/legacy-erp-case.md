# Illustrative case: legacy ERP extraction

[Simular Sai overview](../README.md) | [case-studies index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

> Illustrative case study: a composite scenario written for this reference. It is not a Simular customer story and reports no measured vendor result.

## Situation
Ops extracts ERP status that had no export.

## Approach
Machine: its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work. The team briefed Sai in one outcome per task, watched first runs in VM View, and promoted only proven tasks to routines.
1. Named screens and filters.
2. Row-count reconciliation.
3. Variance flags.
4. Audit log of screens visited.
5. Read-only discipline.

## Controls that mattered
Anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. Every changed record appears in a change list (before, after, source) attached to the task.

## Lessons to copy, and limits
Copy the sequencing (watched one-off, corrections into a Skill, then recurring) and the trust-zone machine split. Do not copy any implied saving: measure credits and human minutes in your own History before claiming a return.
