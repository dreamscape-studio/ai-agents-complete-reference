---
name: rabbit-os3-image-to-task
description: Image to task for rabbit OS3 — use when you share a photo, screenshot or sketch.
---

# rabbit OS3 skill — Image to task

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you share a photo, screenshot or sketch.

## Procedure

1. Ask os3 to describe what it sees before acting
2. Confirm names, numbers and dates it read
3. Then state the task

## Boundary

Image reading errors are common on handwriting and small print; verify digits yourself.

## Evidence of done

Description confirmed by you before any action.

## Worked example

Illustrative scenario (invented details): dictating a voice journal on a walk and wanting it tagged and findable later. The job: You share a photo, screenshot or sketch.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "Ask os3 to describe what it sees before acting" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — ask os3 to describe what it sees before acting; then confirm names, numbers and dates it read; then then state the task.

Output (evidence of done): description confirmed by you before any action. In this scenario that arrives as the program/entry as it behaves on the device itself, not only in preview, dated and checkable against the source in under a minute.

Boundary in play: image reading errors are common on handwriting and small print; verify digits yourself. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Confirm names, numbers and dates it read" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of image to task.
- **Failure:** A generated program looks right in preview but misbehaves on the device (input, timing, offline behaviour). **Recovery:** preview, then test on the device with the real input method before relying on it; keep the previous version to revert to; here that means pausing image to task and confirming r1 and preview route with the owner before continuing.
- **Failure:** A cute micro-app quietly needs network, accounts or permissions its description never mentioned. **Recovery:** review what the program accesses before installing; a timer should not need your contacts; for image to task, re-check r1 and preview route against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: description confirmed by you before any action.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm a dictated entry's names/numbers were captured correctly before filing it (for image to task, against r1 and preview route).
- [ ] Check the program's access/permissions list against what its job requires (for image to task, against r1 and preview route).
- [ ] Boundary held: image reading errors are common on handwriting and small print; verify digits yourself.
- [ ] Uncertain, skipped or guessed items in image to task are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Voice recordings and journals are personal data — know where they are stored and who can hear summaries — in image to task this protects description confirmed by you before any action.
- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance.
- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail.
- Skill-specific boundary for image to task: image reading errors are common on handwriting and small print; verify digits yourself.

## Capability grounding and NOT VERIFIED

Documented basis: work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux (see [rabbit OS3 capabilities](../../capabilities.md)), bounded by this rule in [rabbit OS3 safety and privacy](../../safety-and-privacy.md): approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
