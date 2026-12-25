---
name: rabbit-os3-iterate-r1-from-failure
description: Iterate r1 from failure for rabbit OS3 — use when an r1 program fails in real use.
---

# rabbit OS3 skill — Iterate r1 from failure

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when an r1 program fails in real use.

## Procedure

1. Capture the exact input and wrong output
2. Fix one cause at a time
3. Re-run the failing case plus two neighbours

## Boundary

Do not redesign around a single anecdote without reproducing it.

## Evidence of done

Failure case reproduced, fixed and re-tested.

## Worked example

Illustrative scenario (invented details): sketching a small timer-and-notes program for the r1 during a commute, then previewing it at home. The job: An r1 program fails in real use.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "Capture the exact input and wrong output" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — capture the exact input and wrong output; then fix one cause at a time; then re-run the failing case plus two neighbours.

Output (evidence of done): failure case reproduced, fixed and re-tested. In this scenario that arrives as the program/entry as it behaves on the device itself, not only in preview, dated and checkable against the source in under a minute.

Boundary in play: do not redesign around a single anecdote without reproducing it. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A generated program looks right in preview but misbehaves on the device (input, timing, offline behaviour). **Recovery:** preview, then test on the device with the real input method before relying on it; keep the previous version to revert to; here that means pausing iterate r1 from failure and confirming r1 and preview route with the owner before continuing.
- **Failure:** A cute micro-app quietly needs network, accounts or permissions its description never mentioned. **Recovery:** review what the program accesses before installing; a timer should not need your contacts; for iterate r1 from failure, re-check r1 and preview route against the source before re-running.
- **Failure:** Journal or voice content is shared or summarised more widely than intended. **Recovery:** set the audience for journals explicitly and check where summaries are delivered; in iterate r1 from failure specifically, compare the result with the evidence expected (failure case reproduced, fixed and re-tested) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: failure case reproduced, fixed and re-tested.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Run the program on the device itself, with the input method you will actually use (for iterate r1 from failure, against r1 and preview route).
- [ ] Confirm a dictated entry's names/numbers were captured correctly before filing it (for iterate r1 from failure, against r1 and preview route).
- [ ] Boundary held: do not redesign around a single anecdote without reproducing it.
- [ ] Uncertain, skipped or guessed items in iterate r1 from failure are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance — in iterate r1 from failure this protects failure case reproduced, fixed and re-tested.
- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail.
- Voice recordings and journals are personal data — know where they are stored and who can hear summaries.
- Skill-specific boundary for iterate r1 from failure: do not redesign around a single anecdote without reproducing it.

## Capability grounding and NOT VERIFIED

This skill relies on creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
