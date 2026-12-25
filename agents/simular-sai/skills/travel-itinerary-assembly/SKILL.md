---
name: travel-itinerary-assembly
description: Assemble trip options and an itinerary draft from named sources. Use with Simular Sai when this work recurs across apps or has no API.
---

# Travel itinerary assembly

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Assemble trip options and an itinerary draft from named sources.

## Machine and trust zone
Run it on your own Windows PC via BYOD when a logged-in desktop app or local network resource is required, with sensitive apps closed first. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Search the named travel sites for the stated dates/constraints.
2. Compare total price and times in a table.
3. Draft the itinerary.
4. Book nothing and enter no payment details.

## Approval boundary
Reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.

## Evidence and review
Completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a two-leg trip where the return lands late on a Sunday and Monday morning is already booked solid. The job: Assemble trip options and an itinerary draft from named sources.

- **Input — Source named in the skill instructions:** "Search the named travel sites for the stated dates/constraints" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — search the named travel sites for the stated dates/constraints; then compare total price and times in a table; then draft the itinerary. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried. In this scenario that arrives as a one-page trip sheet: legs, confirmations, and what changed since booking, dated and checkable against the source in under a minute.

Boundary in play: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Compare total price and times in a table" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of travel itinerary assembly.
- **Failure:** A change to one leg silently invalidates the hotel, ride or meeting anchored to the old time. **Recovery:** list everything anchored to the changed time and re-confirm each anchor explicitly; in travel itinerary assembly specifically, compare the result with the evidence expected (completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried) and treat any mismatch as this failure.
- **Failure:** A plan assumes a connection, check-in window or transfer that the actual booking does not allow. **Recovery:** rebuild the timeline from the confirmation documents, not from the summary, and flag any gap under the safe minimum; for travel itinerary assembly, re-check source named in the skill instructions against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Open each confirmation yourself and match date, time, timezone and name spelling against the plan (for travel itinerary assembly, against source named in the skill instructions).
- [ ] Check that every anchored item (ride, hotel, meeting) still fits the final arrival/departure times (for travel itinerary assembly, against source named in the skill instructions).
- [ ] Boundary held: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.
- [ ] Uncertain, skipped or guessed items in travel itinerary assembly are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you — in travel itinerary assembly this protects completed Tasks Summary must reconcile with Artifacts and History; any silent retry or skipped item is reported, not buried.
- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown.
- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow.
- Skill-specific boundary for travel itinerary assembly: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision.

## Capability grounding and NOT VERIFIED

Grounding: [Simular Sai capabilities](../../capabilities.md) documents whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case; [Simular Sai safety and privacy](../../safety-and-privacy.md) sets this boundary: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
