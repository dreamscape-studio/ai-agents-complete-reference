---
name: rabbit-os3-voice-first-micro-app
description: Voice first micro app for rabbit OS3 — use when an r1 program is driven by voice.
---

# rabbit OS3 skill — Voice first micro app

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when an r1 program is driven by voice.

## Procedure

1. List exact phrases it must understand
2. Add a confirmation read-back for anything consequential
3. Design a silent fallback

## Boundary

Voice mishearing is normal; read-back is the safety net.

## Evidence of done

Phrase list with read-back for consequential actions.

## Worked example

Illustrative scenario (invented details): dictating a voice journal on a walk and wanting it tagged and findable later. The job: An r1 program is driven by voice.

- **Input — R1 and preview route:** preview in r1 studio first, then test on the device with its real input method.
- **Input — Starting point named in the procedure:** "List exact phrases it must understand" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — list exact phrases it must understand; then add a confirmation read-back for anything consequential; then design a silent fallback.

Output (evidence of done): phrase list with read-back for consequential actions. In this scenario that arrives as tagged entries with names, numbers and dates read back and confirmed, dated and checkable against the source in under a minute.

Boundary in play: voice mishearing is normal; read-back is the safety net. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Add a confirmation read-back for anything consequential" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of voice first micro app.
- **Failure:** A cute micro-app quietly needs network, accounts or permissions its description never mentioned. **Recovery:** review what the program accesses before installing; a timer should not need your contacts; for voice first micro app, re-check r1 and preview route against the source before re-running.
- **Failure:** Voice input is misheard and the error is stored as fact in notes or reminders. **Recovery:** read back names, numbers and dates for confirmation before anything is saved or scheduled; in voice first micro app specifically, compare the result with the evidence expected (phrase list with read-back for consequential actions) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: phrase list with read-back for consequential actions.
- [ ] Inputs actually used were the ones named (r1 and preview route; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm a dictated entry's names/numbers were captured correctly before filing it (for voice first micro app, against r1 and preview route).
- [ ] Run the program on the device itself, with the input method you will actually use (for voice first micro app, against r1 and preview route).
- [ ] Boundary held: voice mishearing is normal; read-back is the safety net.
- [ ] Uncertain, skipped or guessed items in voice first micro app are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Programs are reviewed for what they access before they run; unknown permissions are a stop, not a detail — in voice first micro app this protects phrase list with read-back for consequential actions.
- Voice recordings and journals are personal data — know where they are stored and who can hear summaries.
- Device limitations (stock, battery, offline behaviour) are planned around, not discovered mid-reliance.
- Skill-specific boundary for voice first micro app: voice mishearing is normal; read-back is the safety net.

## Capability grounding and NOT VERIFIED

Documented basis: creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders (see [rabbit OS3 capabilities](../../capabilities.md)), bounded by this rule in [rabbit OS3 safety and privacy](../../safety-and-privacy.md): approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
