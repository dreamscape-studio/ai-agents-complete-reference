---
name: rabbit-os3-retire-r1-program
description: Retire r1 program for rabbit OS3 — use when a created r1 program is no longer needed.
---

# rabbit OS3 skill — Retire r1 program

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a created r1 program is no longer needed.

## Procedure

1. Remove it from the device
2. Check it left no routines, reminders or connected access behind
3. Note what replaced it

## Boundary

Retired programs must not keep acting in the background.

## Evidence of done

Removal confirmed plus leftover-access check.

## Worked example

Illustrative scenario (invented details): sketching a small timer-and-notes program for the r1 during a commute, then previewing it at home. The job: A created r1 program is no longer needed.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "Remove it from the device" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — remove it from the device; then check it left no routines, reminders or connected access behind; then note what replaced it.

Output (evidence of done): removal confirmed plus leftover-access check. In this scenario that arrives as the program/entry as it behaves on the device itself, not only in preview, dated and checkable against the source in under a minute.

Boundary in play: retired programs must not keep acting in the background. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Remove it from the device" goes wrong in that the destructive step catches items outside the intended set because the selection rule matched more than expected. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of retire r1 program.
- **Failure:** Voice input is misheard and the error is stored as fact in notes or reminders. **Recovery:** read back names, numbers and dates for confirmation before anything is saved or scheduled; in retire r1 program specifically, compare the result with the evidence expected (removal confirmed plus leftover-access check) and treat any mismatch as this failure.
- **Failure:** A generated program looks right in preview but misbehaves on the device (input, timing, offline behaviour). **Recovery:** preview, then test on the device with the real input method before relying on it; keep the previous version to revert to; here that means pausing retire r1 program and confirming r1 and preview route with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: removal confirmed plus leftover-access check.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm a dictated entry's names/numbers were captured correctly before filing it (for retire r1 program, against r1 and preview route).
- [ ] Run the program on the device itself, with the input method you will actually use (for retire r1 program, against r1 and preview route).
- [ ] Boundary held: retired programs must not keep acting in the background.
- [ ] Uncertain, skipped or guessed items in retire r1 program are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance — in retire r1 program this protects removal confirmed plus leftover-access check.
- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail.
- Voice recordings and journals are personal data — know where they are stored and who can hear summaries.
- Skill-specific boundary for retire r1 program: retired programs must not keep acting in the background.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
