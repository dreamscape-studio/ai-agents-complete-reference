---
name: rabbit-os3-button-first-r1-ux
description: Button first r1 ux for rabbit OS3 — use when an r1 program must work without typing.
---

# rabbit OS3 skill — Button first r1 ux

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when an r1 program must work without typing.

## Procedure

1. Map each action to the fewest presses
2. Make the safe action the easiest
3. Show state before asking for a decision

## Boundary

Destructive or spending actions never sit on a single accidental press.

## Evidence of done

Press map with the safe action as default.

## Worked example

Illustrative scenario (invented details): sketching a small timer-and-notes program for the r1 during a commute, then previewing it at home. The job: An r1 program must work without typing.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "Map each action to the fewest presses" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — map each action to the fewest presses; then make the safe action the easiest; then show state before asking for a decision.

Output (evidence of done): press map with the safe action as default. In this scenario that arrives as tagged entries with names, numbers and dates read back and confirmed, dated and checkable against the source in under a minute.

Boundary in play: destructive or spending actions never sit on a single accidental press. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A generated program looks right in preview but misbehaves on the device (input, timing, offline behaviour). **Recovery:** preview, then test on the device with the real input method before relying on it; keep the previous version to revert to; in button first r1 ux specifically, compare the result with the evidence expected (press map with the safe action as default) and treat any mismatch as this failure.
- **Failure:** A cute micro-app quietly needs network, accounts or permissions its description never mentioned. **Recovery:** review what the program accesses before installing; a timer should not need your contacts; for button first r1 ux, re-check r1 and preview route against the source before re-running.
- **Failure:** Voice input is misheard and the error is stored as fact in notes or reminders. **Recovery:** read back names, numbers and dates for confirmation before anything is saved or scheduled; in button first r1 ux specifically, compare the result with the evidence expected (press map with the safe action as default) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: press map with the safe action as default.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm a dictated entry's names/numbers were captured correctly before filing it (for button first r1 ux, against r1 and preview route).
- [ ] Run the program on the device itself, with the input method you will actually use (for button first r1 ux, against r1 and preview route).
- [ ] Boundary held: destructive or spending actions never sit on a single accidental press.
- [ ] Uncertain, skipped or guessed items in button first r1 ux are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Voice recordings and journals are personal data — know where they are stored and who can hear summaries — in button first r1 ux this protects press map with the safe action as default.
- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail.
- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance.
- Skill-specific boundary for button first r1 ux: destructive or spending actions never sit on a single accidental press.

## Capability grounding and NOT VERIFIED

This skill relies on creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
