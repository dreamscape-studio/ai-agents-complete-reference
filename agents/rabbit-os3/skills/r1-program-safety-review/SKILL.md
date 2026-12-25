---
name: rabbit-os3-r1-program-safety-review
description: R1 program safety review for rabbit OS3 — use when a created program touches accounts, messages or money.
---

# rabbit OS3 skill — R1 program safety review

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a created program touches accounts, messages or money.

## Procedure

1. List every external action it can take
2. Remove or gate each one
3. Re-preview after changes

## Boundary

A program you described is still software acting in your name.

## Evidence of done

External-action list with gates, reviewed before real use.

## Worked example

Illustrative scenario (invented details): sketching a small timer-and-notes program for the r1 during a commute, then previewing it at home. The job: A created program touches accounts, messages or money.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "List every external action it can take" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — list every external action it can take; then remove or gate each one; then re-preview after changes.

Output (evidence of done): external-action list with gates, reviewed before real use. In this scenario that arrives as the program/entry as it behaves on the device itself, not only in preview, dated and checkable against the source in under a minute.

Boundary in play: a program you described is still software acting in your name. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Remove or gate each one" goes wrong in that the destructive step catches items outside the intended set because the selection rule matched more than expected. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of r1 program safety review.
- **Failure:** A cute micro-app quietly needs network, accounts or permissions its description never mentioned. **Recovery:** review what the program accesses before installing; a timer should not need your contacts; for r1 program safety review, re-check r1 and preview route against the source before re-running.
- **Failure:** Voice input is misheard and the error is stored as fact in notes or reminders. **Recovery:** read back names, numbers and dates for confirmation before anything is saved or scheduled; in r1 program safety review specifically, compare the result with the evidence expected (external-action list with gates, reviewed before real use) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: external-action list with gates, reviewed before real use.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Run the program on the device itself, with the input method you will actually use (for r1 program safety review, against r1 and preview route).
- [ ] Check the program's access/permissions list against what its job requires (for r1 program safety review, against r1 and preview route).
- [ ] Boundary held: a program you described is still software acting in your name.
- [ ] Uncertain, skipped or guessed items in r1 program safety review are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Voice recordings and journals are personal data — know where they are stored and who can hear summaries — in r1 program safety review this protects external-action list with gates, reviewed before real use.
- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance.
- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail.
- Skill-specific boundary for r1 program safety review: a program you described is still software acting in your name.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: money ceilings — plan price, credits and usage count toward one ceiling you set, and usage caps are opaque. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
