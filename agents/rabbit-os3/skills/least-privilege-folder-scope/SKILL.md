---
name: rabbit-os3-least-privilege-folder-scope
description: Least privilege folder scope for rabbit OS3 — use when a task needs files on a connected computer.
---

# rabbit OS3 skill — Least privilege folder scope

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a task needs files on a connected computer.

## Procedure

1. Name one working folder instead of a whole drive
2. Copy inputs in and outputs out
3. Keep credentials, tax records and family photos outside that folder

## Boundary

Full-drive or full-access mode is refused for routine work; widen scope one folder at a time.

## Evidence of done

The task brief shows the exact folder path and nothing broader.

## Worked example

Illustrative scenario (invented details): a downloads folder with 300 files, three versions of the same report and no naming discipline. The job: A task needs files on a connected computer.

- **Input — Connected computer for least privilege folder scope:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Name one working folder instead of a whole drive" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — name one working folder instead of a whole drive; then copy inputs in and outputs out; then keep credentials, tax records and family photos outside that folder.

Output (evidence of done): the task brief shows the exact folder path and nothing broader. In this scenario that arrives as a manifest of files touched, checksums/counts, and anything skipped with its reason, dated and checkable against the source in under a minute.

Boundary in play: full-drive or full-access mode is refused for routine work; widen scope one folder at a time. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Two files with the same name but different content are treated as duplicates and one is discarded. **Recovery:** compare content (checksum or size plus date), never name alone, before calling anything a duplicate; in least privilege folder scope specifically, compare the result with the evidence expected (the task brief shows the exact folder path and nothing broader) and treat any mismatch as this failure.
- **Failure:** A conversion or extraction quietly drops tables, footnotes, annotations or embedded images. **Recovery:** check the output against a fidelity list — page count, tables, images — on a sample before running the batch; in least privilege folder scope specifically, compare the result with the evidence expected (the task brief shows the exact folder path and nothing broader) and treat any mismatch as this failure.
- **Failure:** A batch operation renames, moves or overwrites the wrong set because the pattern matched more than intended. **Recovery:** require a preview mapping every affected item before anything changes, and approve the mapping, not the intention; here that means pausing least privilege folder scope and confirming connected computer for least privilege folder scope with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: the task brief shows the exact folder path and nothing broader.
- [ ] Inputs actually used were the ones named (connected computer for least privilege folder scope; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Compare counts before and after (files in, files out) and reconcile any difference by name (for least privilege folder scope, against connected computer for least privilege folder scope).
- [ ] Open a sample of outputs and check content, not just filenames (for least privilege folder scope, against connected computer for least privilege folder scope).
- [ ] Boundary held: full-drive or full-access mode is refused for routine work; widen scope one folder at a time.
- [ ] Uncertain, skipped or guessed items in least privilege folder scope are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change — in least privilege folder scope this protects the task brief shows the exact folder path and nothing broader.
- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed'.
- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation.
- Skill-specific boundary for least privilege folder scope: full-drive or full-access mode is refused for routine work; widen scope one folder at a time.

## Capability grounding and NOT VERIFIED

This skill relies on work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: least privilege — read-only before write, one machine/folder scope at a time, revoke what you stop using.

NOT VERIFIED: usage limits are opaque (weekly and five-hour caps, no task-equivalent allowance), so cost per task cannot be predicted from the plan alone. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
