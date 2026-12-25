---
name: rabbit-os3-r1-offline-expectation-check
description: R1 offline expectation check for rabbit OS3 — use when you assume an r1 program works without connectivity.
---

# rabbit OS3 skill — R1 offline expectation check

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you assume an r1 program works without connectivity.

## Procedure

1. Test it with connectivity off before depending on it
2. Record what still works
3. Mark anything untested not verified

## Boundary

Offline behaviour is not verified until you have seen it.

## Evidence of done

Offline test result or an explicit not verified note.

## Worked example

Illustrative scenario (invented details): sketching a small timer-and-notes program for the r1 during a commute, then previewing it at home. The job: You assume an r1 program works without connectivity.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "Test it with connectivity off before depending on it" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — test it with connectivity off before depending on it; then record what still works; then mark anything untested not verified.

Output (evidence of done): offline test result or an explicit not verified note. In this scenario that arrives as the program/entry as it behaves on the device itself, not only in preview, dated and checkable against the source in under a minute.

Boundary in play: offline behaviour is not verified until you have seen it. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Test it with connectivity off before depending on it" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of r1 offline expectation check.
- **Failure:** Journal or voice content is shared or summarised more widely than intended. **Recovery:** set the audience for journals explicitly and check where summaries are delivered; here that means pausing r1 offline expectation check and confirming r1 and preview route with the owner before continuing.
- **Failure:** Voice input is misheard and the error is stored as fact in notes or reminders. **Recovery:** read back names, numbers and dates for confirmation before anything is saved or scheduled; in r1 offline expectation check specifically, compare the result with the evidence expected (offline test result or an explicit not verified note) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: offline test result or an explicit not verified note.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Check the program's access/permissions list against what its job requires (for r1 offline expectation check, against r1 and preview route).
- [ ] Run the program on the device itself, with the input method you will actually use (for r1 offline expectation check, against r1 and preview route).
- [ ] Boundary held: offline behaviour is not verified until you have seen it.
- [ ] Uncertain, skipped or guessed items in r1 offline expectation check are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail — in r1 offline expectation check this protects offline test result or an explicit not verified note.
- Voice recordings and journals are personal data — know where they are stored and who can hear summaries.
- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance.
- Skill-specific boundary for r1 offline expectation check: offline behaviour is not verified until you have seen it.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
