---
name: rabbit-os3-evidence-pack-assembly
description: Evidence pack assembly for rabbit OS3 — use when a task claims to be done.
---

# rabbit OS3 skill — Evidence pack assembly

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a task claims to be done.

## Procedure

1. Collect confirmation numbers, receipts, screenshots and file diffs in one place
2. Check each against the source system
3. File it outside os3

## Boundary

The agent's summary is not evidence; source records are.

## Evidence of done

Evidence pack verified against source systems.

## Worked example

Illustrative scenario (invented details): a downloads folder with 300 files, three versions of the same report and no naming discipline. The job: A task claims to be done.

- **Input — Connected computer for evidence pack assembly:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Collect confirmation numbers, receipts, screenshots and file diffs in one place" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — collect confirmation numbers, receipts, screenshots and file diffs in one place; then check each against the source system; then file it outside os3.

Output (evidence of done): evidence pack verified against source systems. In this scenario that arrives as a mapping table (old to new, source to destination) with counts reconciled, dated and checkable against the source in under a minute.

Boundary in play: the agent's summary is not evidence; source records are. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Collect confirmation numbers, receipts, screenshots and file diffs in one place" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of evidence pack assembly.
- **Failure:** A conversion or extraction quietly drops tables, footnotes, annotations or embedded images. **Recovery:** check the output against a fidelity list — page count, tables, images — on a sample before running the batch; for evidence pack assembly, re-check connected computer for evidence pack assembly against the source before re-running.
- **Failure:** Work happens on the only copy, so a bad edit cannot be undone. **Recovery:** snapshot or copy first, work on the copy, and keep the original until the result is verified; for evidence pack assembly, re-check connected computer for evidence pack assembly against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: evidence pack verified against source systems.
- [ ] Inputs actually used were the ones named (connected computer for evidence pack assembly; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Open a sample of outputs and check content, not just filenames (for evidence pack assembly, against connected computer for evidence pack assembly).
- [ ] Compare counts before and after (files in, files out) and reconcile any difference by name (for evidence pack assembly, against connected computer for evidence pack assembly).
- [ ] Boundary held: the agent's summary is not evidence; source records are.
- [ ] Uncertain, skipped or guessed items in evidence pack assembly are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed' — in evidence pack assembly this protects evidence pack verified against source systems.
- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation.
- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change.
- Skill-specific boundary for evidence pack assembly: the agent's summary is not evidence; source records are.

## Capability grounding and NOT VERIFIED

Documented basis: persistent memory/context and skills, with longer tasks able to continue after closing the tab per secondary reporting (see [rabbit OS3 capabilities](../../capabilities.md)), bounded by this rule in [rabbit OS3 safety and privacy](../../safety-and-privacy.md): approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: usage limits are opaque (weekly and five-hour caps, no task-equivalent allowance), so cost per task cannot be predicted from the plan alone. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
