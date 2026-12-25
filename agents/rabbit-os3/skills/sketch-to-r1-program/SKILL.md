---
name: rabbit-os3-sketch-to-r1-program
description: Sketch to r1 program for rabbit OS3 — use when you describe or sketch a small native r1 program.
---

# rabbit OS3 skill — Sketch to r1 program

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you describe or sketch a small native r1 program.

## Procedure

1. State the one job, inputs and button/voice flow
2. Preview in r1 studio
3. Test the failure case, not only the happy path

## Boundary

Small programs still need a stop/exit path and honest error messages.

## Evidence of done

Preview tested with one success and one failure case.

## Worked example

Illustrative scenario (invented details): sketching a small timer-and-notes program for the r1 during a commute, then previewing it at home. The job: You describe or sketch a small native r1 program.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "State the one job, inputs and button/voice flow" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — state the one job, inputs and button/voice flow; then preview in r1 studio; then test the failure case, not only the happy path.

Output (evidence of done): preview tested with one success and one failure case. In this scenario that arrives as the program/entry as it behaves on the device itself, not only in preview, dated and checkable against the source in under a minute.

Boundary in play: small programs still need a stop/exit path and honest error messages. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Journal or voice content is shared or summarised more widely than intended. **Recovery:** set the audience for journals explicitly and check where summaries are delivered; in sketch to r1 program specifically, compare the result with the evidence expected (preview tested with one success and one failure case) and treat any mismatch as this failure.
- **Failure:** A cute micro-app quietly needs network, accounts or permissions its description never mentioned. **Recovery:** review what the program accesses before installing; a timer should not need your contacts; here that means pausing sketch to r1 program and confirming r1 and preview route with the owner before continuing.
- **Failure:** A generated program looks right in preview but misbehaves on the device (input, timing, offline behaviour). **Recovery:** preview, then test on the device with the real input method before relying on it; keep the previous version to revert to; here that means pausing sketch to r1 program and confirming r1 and preview route with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: preview tested with one success and one failure case.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm a dictated entry's names/numbers were captured correctly before filing it (for sketch to r1 program, against r1 and preview route).
- [ ] Run the program on the device itself, with the input method you will actually use (for sketch to r1 program, against r1 and preview route).
- [ ] Boundary held: small programs still need a stop/exit path and honest error messages.
- [ ] Uncertain, skipped or guessed items in sketch to r1 program are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail — in sketch to r1 program this protects preview tested with one success and one failure case.
- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance.
- Voice recordings and journals are personal data — know where they are stored and who can hear summaries.
- Skill-specific boundary for sketch to r1 program: small programs still need a stop/exit path and honest error messages.

## Capability grounding and NOT VERIFIED

This skill relies on creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
