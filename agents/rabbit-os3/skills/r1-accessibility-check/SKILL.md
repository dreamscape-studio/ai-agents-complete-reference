---
name: rabbit-os3-r1-accessibility-check
description: R1 accessibility check for rabbit OS3 — use when someone with low vision, hearing or dexterity will use the r1.
---

# rabbit OS3 skill — R1 accessibility check

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when someone with low vision, hearing or dexterity will use the r1.

## Procedure

1. Check text size, contrast, voice alternatives and press targets
2. Test in bright light and noise
3. Simplify until it works there

## Boundary

Accessibility on a small device is a design constraint, not polish.

## Evidence of done

Check notes from bright/noisy real-world testing.

## Worked example

Illustrative scenario (invented details): dictating a voice journal on a walk and wanting it tagged and findable later. The job: Someone with low vision, hearing or dexterity will use the r1.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "Check text size, contrast, voice alternatives and press targets" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — check text size, contrast, voice alternatives and press targets; then test in bright light and noise; then simplify until it works there.

Output (evidence of done): check notes from bright/noisy real-world testing. In this scenario that arrives as tagged entries with names, numbers and dates read back and confirmed, dated and checkable against the source in under a minute.

Boundary in play: accessibility on a small device is a design constraint, not polish. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A cute micro-app quietly needs network, accounts or permissions its description never mentioned. **Recovery:** review what the program accesses before installing; a timer should not need your contacts; for r1 accessibility check, re-check r1 and preview route against the source before re-running.
- **Failure:** Voice input is misheard and the error is stored as fact in notes or reminders. **Recovery:** read back names, numbers and dates for confirmation before anything is saved or scheduled; here that means pausing r1 accessibility check and confirming r1 and preview route with the owner before continuing.
- **Failure:** Journal or voice content is shared or summarised more widely than intended. **Recovery:** set the audience for journals explicitly and check where summaries are delivered; in r1 accessibility check specifically, compare the result with the evidence expected (check notes from bright/noisy real-world testing) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: check notes from bright/noisy real-world testing.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm a dictated entry's names/numbers were captured correctly before filing it (for r1 accessibility check, against r1 and preview route).
- [ ] Run the program on the device itself, with the input method you will actually use (for r1 accessibility check, against r1 and preview route).
- [ ] Boundary held: accessibility on a small device is a design constraint, not polish.
- [ ] Uncertain, skipped or guessed items in r1 accessibility check are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail — in r1 accessibility check this protects check notes from bright/noisy real-world testing.
- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance.
- Voice recordings and journals are personal data — know where they are stored and who can hear summaries.
- Skill-specific boundary for r1 accessibility check: accessibility on a small device is a design constraint, not polish.

## Capability grounding and NOT VERIFIED

Documented basis: creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders (see [rabbit OS3 capabilities](../../capabilities.md)), bounded by this rule in [rabbit OS3 safety and privacy](../../safety-and-privacy.md): approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
