---
name: fambot-shared-parents-deep-dive-routine
description: "Shared Both-Parent Plan: Deep-dive Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# Shared Both-Parent Plan: Deep-dive Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for deep-dive routine work centred on shared both-parent plan. Documented basis: a shared family account gives both parents the same plan. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Both parents devices and notification settings
- Who is primary for which domain
- Conflict resolution when plans diverge
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Confirm both phones show the same tomorrow plan
2. Assign domains so nothing is double-owned or unowned
3. Review divergence incidents monthly

## Guardrails specific to this skill
- Design against: Parents acting on different versions of tomorrow.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Plan changes affecting both parents are confirmed in the shared view. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Same-plan screenshots or checks from both devices. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Parents acting on different versions of tomorrow.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Watch this for me: deep-dive routine work centred on shared both-parent plan. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Monday 16 August at 17:00 or when I say stop. Quiet hours always apply."

**Run.** For deep-dive routine work centred on shared both-parent plan, Fambot works the skill in order: (1) Confirm both phones show the same tomorrow plan; (2) Assign domains so nothing is double-owned or unowned; (3) Review divergence incidents monthly. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (deep-dive routine work centred on shared both-parent plan), plus a plain statement of anything still open. That matches this skill's evidence bar: Same-plan screenshots or checks from both devices. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Parents acting on different versions of tomorrow — the named risk for shared both-parent plan: deep-dive routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Duplicate alerts for one change arrive on two channels and contradictory actions follow.** Recovery: One alerting channel per watch; other channels get the digest, and every alert carries the observed timestamp.
- **A false alarm or duplicate trains both parents to ignore the plan, and a real deadline is then missed.** Recovery: Log false alarms and duplicates with dates, tune the digest, and report repeat extraction errors as beta feedback with the source example.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in shared both-parent plan: deep-dive routine, that means 'deep-dive routine work centred on shared both-parent plan' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Evidence for shared both-parent plan: deep-dive routine is present and checked at the source: Same-plan screenshots or checks from both devices.
- [ ] Inputs for shared both-parent plan: deep-dive routine were confirmed before starting, in particular: Both parents devices and notification settings.
- [ ] The approval gate held: nothing in shared both-parent plan: deep-dive routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Alert channels respect the same quiet hours as every other proactive message.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- Fambot-specific, applied to shared both-parent plan: deep-dive routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.

## Capability grounding

For shared both-parent plan: deep-dive routine (deep-dive routine work centred on shared both-parent plan), this skill rests on documented Fambot capability: multiple kids, schools and schedules under a shared family account so both parents get the same plan (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
