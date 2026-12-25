---
name: rabbit-os3-desktop-deep-work-session
description: Desktop deep work session for rabbit OS3 — use when a task needs long documents or many files.
---

# rabbit OS3 skill — Desktop deep work session

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a task needs long documents or many files.

## Procedure

1. Use the desktop app or web workspace with the connected computer named
2. Work in named folders
3. End with an evidence summary you can re-open

## Boundary

Deep work still runs under the same approval gates as quick chat.

## Evidence of done

Session summary listing files changed and evidence links.

## Worked example

Illustrative scenario (invented details): a downloads folder with 300 files, three versions of the same report and no naming discipline. The job: A task needs long documents or many files.

- **Input — Connected computer for desktop deep work session:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Use the desktop app or web workspace with the connected computer named" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — use the desktop app or web workspace with the connected computer named; then work in named folders; then end with an evidence summary you can re-open.

Output (evidence of done): session summary listing files changed and evidence links. In this scenario that arrives as a manifest of files touched, checksums/counts, and anything skipped with its reason, dated and checkable against the source in under a minute.

Boundary in play: deep work still runs under the same approval gates as quick chat. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Use the desktop app or web workspace with the connected computer named" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of desktop deep work session.
- **Failure:** A conversion or extraction quietly drops tables, footnotes, annotations or embedded images. **Recovery:** check the output against a fidelity list — page count, tables, images — on a sample before running the batch; here that means pausing desktop deep work session and confirming connected computer for desktop deep work session with the owner before continuing.
- **Failure:** Work happens on the only copy, so a bad edit cannot be undone. **Recovery:** snapshot or copy first, work on the copy, and keep the original until the result is verified; in desktop deep work session specifically, compare the result with the evidence expected (session summary listing files changed and evidence links) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: session summary listing files changed and evidence links.
- [ ] Inputs actually used were the ones named (connected computer for desktop deep work session; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm the backup/snapshot exists and can be opened before deleting or overwriting anything (for desktop deep work session, against connected computer for desktop deep work session).
- [ ] Open a sample of outputs and check content, not just filenames (for desktop deep work session, against connected computer for desktop deep work session).
- [ ] Boundary held: deep work still runs under the same approval gates as quick chat.
- [ ] Uncertain, skipped or guessed items in desktop deep work session are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation — in desktop deep work session this protects session summary listing files changed and evidence links.
- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed'.
- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change.
- Skill-specific boundary for desktop deep work session: deep work still runs under the same approval gates as quick chat.

## Capability grounding and NOT VERIFIED

This skill relies on work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: usage limits are opaque (weekly and five-hour caps, no task-equivalent allowance), so cost per task cannot be predicted from the plan alone. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
