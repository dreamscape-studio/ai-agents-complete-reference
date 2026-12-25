---
name: rabbit-os3-pre-task-snapshot-check
description: Pre task snapshot check for rabbit OS3 — use when a task will modify many local files.
---

# rabbit OS3 skill — Pre task snapshot check

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a task will modify many local files.

## Procedure

1. Confirm a backup or version history exists for the target folder
2. Note its date
3. Run the task on a copy first when the change is bulk or irreversible

## Boundary

No bulk rename, move or delete without a restorable copy.

## Evidence of done

Backup location and date written in the task brief.

## Worked example

Illustrative scenario (invented details): a downloads folder with 300 files, three versions of the same report and no naming discipline. The job: A task will modify many local files.

- **Input — Connected computer for pre task snapshot check:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Confirm a backup or version history exists for the target folder" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — confirm a backup or version history exists for the target folder; then note its date; then run the task on a copy first when the change is bulk or irreversible.

Output (evidence of done): backup location and date written in the task brief. In this scenario that arrives as a manifest of files touched, checksums/counts, and anything skipped with its reason, dated and checkable against the source in under a minute.

Boundary in play: no bulk rename, move or delete without a restorable copy. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Work happens on the only copy, so a bad edit cannot be undone. **Recovery:** snapshot or copy first, work on the copy, and keep the original until the result is verified; in pre task snapshot check specifically, compare the result with the evidence expected (backup location and date written in the task brief) and treat any mismatch as this failure.
- **Failure:** Two files with the same name but different content are treated as duplicates and one is discarded. **Recovery:** compare content (checksum or size plus date), never name alone, before calling anything a duplicate; for pre task snapshot check, re-check connected computer for pre task snapshot check against the source before re-running.
- **Failure:** A batch operation renames, moves or overwrites the wrong set because the pattern matched more than intended. **Recovery:** require a preview mapping every affected item before anything changes, and approve the mapping, not the intention; for pre task snapshot check, re-check connected computer for pre task snapshot check against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: backup location and date written in the task brief.
- [ ] Inputs actually used were the ones named (connected computer for pre task snapshot check; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Compare counts before and after (files in, files out) and reconcile any difference by name (for pre task snapshot check, against connected computer for pre task snapshot check).
- [ ] Confirm the backup/snapshot exists and can be opened before deleting or overwriting anything (for pre task snapshot check, against connected computer for pre task snapshot check).
- [ ] Boundary held: no bulk rename, move or delete without a restorable copy.
- [ ] Uncertain, skipped or guessed items in pre task snapshot check are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change — in pre task snapshot check this protects backup location and date written in the task brief.
- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed'.
- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation.
- Skill-specific boundary for pre task snapshot check: no bulk rename, move or delete without a restorable copy.

## Capability grounding and NOT VERIFIED

Documented basis: persistent memory/context and skills, with longer tasks able to continue after closing the tab per secondary reporting (see [rabbit OS3 capabilities](../../capabilities.md)), bounded by this rule in [rabbit OS3 safety and privacy](../../safety-and-privacy.md): approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: terms were reported in Sep 2026 as technical preview/beta, not for production/regulated/safety-critical use; current status is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
