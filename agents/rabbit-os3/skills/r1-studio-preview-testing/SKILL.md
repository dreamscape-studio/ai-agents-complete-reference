---
name: rabbit-os3-r1-studio-preview-testing
description: R1 studio preview testing for rabbit OS3 — use when a created r1 app or game is ready to preview.
---

# rabbit OS3 skill — R1 studio preview testing

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a created r1 app or game is ready to preview.

## Procedure

1. Test every button and voice command
2. Check text fits the small screen
3. Confirm it does nothing unexpected with your account or data

## Boundary

Preview success is not proof of safety on the real device.

## Evidence of done

Test notes covering each control and the exit path.

## Worked example

Illustrative scenario (invented details): sketching a small timer-and-notes program for the r1 during a commute, then previewing it at home. The job: A created r1 app or game is ready to preview.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "Test every button and voice command" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — test every button and voice command; then check text fits the small screen; then confirm it does nothing unexpected with your account or data.

Output (evidence of done): test notes covering each control and the exit path. In this scenario that arrives as tagged entries with names, numbers and dates read back and confirmed, dated and checkable against the source in under a minute.

Boundary in play: preview success is not proof of safety on the real device. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Voice input is misheard and the error is stored as fact in notes or reminders. **Recovery:** read back names, numbers and dates for confirmation before anything is saved or scheduled; here that means pausing r1 studio preview testing and confirming r1 and preview route with the owner before continuing.
- **Failure:** A cute micro-app quietly needs network, accounts or permissions its description never mentioned. **Recovery:** review what the program accesses before installing; a timer should not need your contacts; in r1 studio preview testing specifically, compare the result with the evidence expected (test notes covering each control and the exit path) and treat any mismatch as this failure.
- **Failure:** Journal or voice content is shared or summarised more widely than intended. **Recovery:** set the audience for journals explicitly and check where summaries are delivered; for r1 studio preview testing, re-check r1 and preview route against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: test notes covering each control and the exit path.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Run the program on the device itself, with the input method you will actually use (for r1 studio preview testing, against r1 and preview route).
- [ ] Check the program's access/permissions list against what its job requires (for r1 studio preview testing, against r1 and preview route).
- [ ] Boundary held: preview success is not proof of safety on the real device.
- [ ] Uncertain, skipped or guessed items in r1 studio preview testing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Voice recordings and journals are personal data — know where they are stored and who can hear summaries — in r1 studio preview testing this protects test notes covering each control and the exit path.
- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail.
- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance.
- Skill-specific boundary for r1 studio preview testing: preview success is not proof of safety on the real device.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
