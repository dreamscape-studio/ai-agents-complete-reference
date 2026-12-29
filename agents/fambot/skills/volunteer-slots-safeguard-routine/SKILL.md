---
name: fambot-volunteer-slots-safeguard-routine
description: "Volunteer Slot Tracking: Safeguard Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# Volunteer Slot Tracking: Safeguard Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for safeguard routine work centred on volunteer slot tracking. Documented basis: volunteer sign-ups and slots are extracted from school mail. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Slots you can realistically fill
- Background-check requirements
- Cancellation etiquette
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Choose slots during the Sunday scan
2. Confirm commitment in the school system
3. Log hours if the school tracks them

## Guardrails specific to this skill
- Design against: Double-committing both parents to the same slot.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Committing to volunteer is a parent decision per slot. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Volunteer commitments with confirmations. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Double-committing both parents to the same slot.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Keep on top of this: safeguard routine work centred on volunteer slot tracking. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (Friday 15 January at 11:45)."

**Run.** For safeguard routine work centred on volunteer slot tracking, Fambot works the skill in order: (1) Choose slots during the Sunday scan; (2) Confirm commitment in the school system; (3) Log hours if the school tracks them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (safeguard routine work centred on volunteer slot tracking), plus a plain statement of anything still open. That matches this skill's evidence bar: Volunteer commitments with confirmations. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Double-committing both parents to the same slot — the named risk for volunteer slot tracking: safeguard routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in volunteer slot tracking: safeguard routine, that means 'safeguard routine work centred on volunteer slot tracking' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm the physical item (slip, kit, costume) is staged where the plan says it is.
- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Evidence for volunteer slot tracking: safeguard routine is present and checked at the source: Volunteer commitments with confirmations.
- [ ] Inputs for volunteer slot tracking: safeguard routine were confirmed before starting, in particular: Slots you can realistically fill.
- [ ] The approval gate held: nothing in volunteer slot tracking: safeguard routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.
- Fambot-specific, applied to volunteer slot tracking: safeguard routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.

## Capability grounding

For volunteer slot tracking: safeguard routine (safeguard routine work centred on volunteer slot tracking), this skill rests on documented Fambot capability: extracting permission slips, RSVPs, sign-up deadlines, early dismissal, theme days and what to wear/bring from school email (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
