---
name: rabbit-os3-r1-voice-journal
description: R1 voice journal for rabbit OS3 — use when you want hands-free journal or notes on the r1.
---

# rabbit OS3 skill — R1 voice journal

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you want hands-free journal or notes on the r1.

## Procedure

1. Dictate in short entries
2. Ask for a same-day transcript check
3. Correct names and numbers while memory is fresh

## Boundary

Journal content passes through cloud/model services; keep secrets out of dictation.

## Evidence of done

Corrected transcript stored where you chose, not only on device.

## Worked example

Illustrative scenario (invented details): dictating a voice journal on a walk and wanting it tagged and findable later. The job: You want hands-free journal or notes on the r1.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "Dictate in short entries" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — dictate in short entries; then ask for a same-day transcript check; then correct names and numbers while memory is fresh.

Output (evidence of done): corrected transcript stored where you chose, not only on device. In this scenario that arrives as tagged entries with names, numbers and dates read back and confirmed, dated and checkable against the source in under a minute.

Boundary in play: journal content passes through cloud/model services; keep secrets out of dictation. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A generated program looks right in preview but misbehaves on the device (input, timing, offline behaviour). **Recovery:** preview, then test on the device with the real input method before relying on it; keep the previous version to revert to; in r1 voice journal specifically, compare the result with the evidence expected (corrected transcript stored where you chose, not only on device) and treat any mismatch as this failure.
- **Failure:** A cute micro-app quietly needs network, accounts or permissions its description never mentioned. **Recovery:** review what the program accesses before installing; a timer should not need your contacts; in r1 voice journal specifically, compare the result with the evidence expected (corrected transcript stored where you chose, not only on device) and treat any mismatch as this failure.
- **Failure:** Journal or voice content is shared or summarised more widely than intended. **Recovery:** set the audience for journals explicitly and check where summaries are delivered; for r1 voice journal, re-check r1 and preview route against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: corrected transcript stored where you chose, not only on device.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Check the program's access/permissions list against what its job requires (for r1 voice journal, against r1 and preview route).
- [ ] Confirm a dictated entry's names/numbers were captured correctly before filing it (for r1 voice journal, against r1 and preview route).
- [ ] Boundary held: journal content passes through cloud/model services; keep secrets out of dictation.
- [ ] Uncertain, skipped or guessed items in r1 voice journal are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail — in r1 voice journal this protects corrected transcript stored where you chose, not only on device.
- Voice recordings and journals are personal data — know where they are stored and who can hear summaries.
- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance.
- Skill-specific boundary for r1 voice journal: journal content passes through cloud/model services; keep secrets out of dictation.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
