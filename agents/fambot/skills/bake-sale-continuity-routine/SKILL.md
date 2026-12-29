---
name: fambot-bake-sale-continuity-routine
description: "Bake Sale and Contributions: Continuity Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# Bake Sale and Contributions: Continuity Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for continuity routine work centred on bake sale and contributions. Documented basis: contribution items and bake sales appear in newsletters. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Allergy rules per classroom
- Budget for contributions
- Homemade versus bought expectations
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Check allergy rules before choosing items
2. Buy or bake the evening before
3. Label items as the school requires

## Guardrails specific to this skill
- Design against: Nut items sent into a nut-free classroom.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Food contributions follow school allergy policy exactly. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Contribution log with allergy check marks. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Nut items sent into a nut-free classroom.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Keep on top of this: continuity routine work centred on bake sale and contributions. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (Saturday 06 March evening)."

**Run.** For continuity routine work centred on bake sale and contributions, Fambot works the skill in order: (1) Check allergy rules before choosing items; (2) Buy or bake the evening before; (3) Label items as the school requires. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (continuity routine work centred on bake sale and contributions), plus a plain statement of anything still open. That matches this skill's evidence bar: Contribution log with allergy check marks. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Nut items sent into a nut-free classroom — the named risk for bake sale and contributions: continuity routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in bake sale and contributions: continuity routine, that means 'continuity routine work centred on bake sale and contributions' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm both parents see the same plan and ownership is a name, not 'us'.
- [ ] Confirm the physical item (slip, kit, costume) is staged where the plan says it is.
- [ ] Evidence for bake sale and contributions: continuity routine is present and checked at the source: Contribution log with allergy check marks.
- [ ] Inputs for bake sale and contributions: continuity routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in bake sale and contributions: continuity routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.
- Fambot-specific, applied to bake sale and contributions: continuity routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For bake sale and contributions: continuity routine (continuity routine work centred on bake sale and contributions), this skill rests on documented Fambot capability: extracting permission slips, RSVPs, sign-up deadlines, early dismissal, theme days and what to wear/bring from school email (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
