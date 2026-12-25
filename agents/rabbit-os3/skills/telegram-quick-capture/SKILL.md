---
name: rabbit-os3-telegram-quick-capture
description: Telegram quick capture for rabbit OS3 — use when an idea or errand occurs away from your desk.
---

# rabbit OS3 skill — Telegram quick capture

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when an idea or errand occurs away from your desk.

## Procedure

1. Send one short capture message with a verb and a deadline
2. Let os3 file it without acting
3. Triage captures daily in the web workspace

## Boundary

Capture is not authorisation: no sending or spending from a capture alone.

## Evidence of done

A capture list triaged into do, schedule or discard.

## Worked example

Illustrative scenario (invented details): a downloads folder with 300 files, three versions of the same report and no naming discipline. The job: An idea or errand occurs away from your desk.

- **Input — Connected computer for telegram quick capture:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Send one short capture message with a verb and a deadline" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — send one short capture message with a verb and a deadline; then let os3 file it without acting; then triage captures daily in the web workspace.

Output (evidence of done): a capture list triaged into do, schedule or discard. In this scenario that arrives as a mapping table (old to new, source to destination) with counts reconciled, dated and checkable against the source in under a minute.

Boundary in play: capture is not authorisation: no sending or spending from a capture alone. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Send one short capture message with a verb and a deadline" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of telegram quick capture.
- **Failure:** Work happens on the only copy, so a bad edit cannot be undone. **Recovery:** snapshot or copy first, work on the copy, and keep the original until the result is verified; in telegram quick capture specifically, compare the result with the evidence expected (a capture list triaged into do, schedule or discard) and treat any mismatch as this failure.
- **Failure:** A conversion or extraction quietly drops tables, footnotes, annotations or embedded images. **Recovery:** check the output against a fidelity list — page count, tables, images — on a sample before running the batch; here that means pausing telegram quick capture and confirming connected computer for telegram quick capture with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: a capture list triaged into do, schedule or discard.
- [ ] Inputs actually used were the ones named (connected computer for telegram quick capture; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Open a sample of outputs and check content, not just filenames (for telegram quick capture, against connected computer for telegram quick capture).
- [ ] Confirm the backup/snapshot exists and can be opened before deleting or overwriting anything (for telegram quick capture, against connected computer for telegram quick capture).
- [ ] Boundary held: capture is not authorisation: no sending or spending from a capture alone.
- [ ] Uncertain, skipped or guessed items in telegram quick capture are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change — in telegram quick capture this protects a capture list triaged into do, schedule or discard.
- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed'.
- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation.
- Skill-specific boundary for telegram quick capture: capture is not authorisation: no sending or spending from a capture alone.

## Capability grounding and NOT VERIFIED

This skill relies on work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: the hybrid cloud design means chats, memory and task content pass through rabbit/model providers even when execution is local. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
