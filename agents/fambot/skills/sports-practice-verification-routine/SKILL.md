---
name: fambot-sports-practice-verification-routine
description: "Sports Practice Changes: Verification Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# Sports Practice Changes: Verification Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for verification routine work centred on sports practice changes. Documented basis: practice changes and equipment needs surface from activity mail. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Teams, coaches and sender addresses
- Kit per sport
- Carpool arrangements
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Map coach senders so changes are recognised
2. Check kit against the digest the night before
3. Confirm carpool changes between parents directly

## Guardrails specific to this skill
- Design against: Practice moved and the digest item sat unread.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Carpool changes are confirmed person to person. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Practice change log with acknowledgement. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Practice moved and the digest item sat unread.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Keep on top of this: verification routine work centred on sports practice changes. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (Friday 09 July evening)."

**Run.** For verification routine work centred on sports practice changes, Fambot works the skill in order: (1) Map coach senders so changes are recognised; (2) Check kit against the digest the night before; (3) Confirm carpool changes between parents directly. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (verification routine work centred on sports practice changes), plus a plain statement of anything still open. That matches this skill's evidence bar: Practice change log with acknowledgement. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Practice moved and the digest item sat unread — the named risk for sports practice changes: verification routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Two children or two schools produce near-identical items and the wrong child's date or kit is prepared.** Recovery: Separate by child and school in every entry; spot-check the highest-stakes item against its source email.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in sports practice changes: verification routine, that means 'verification routine work centred on sports practice changes' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Spot-check the highest-stakes item against the source school email or calendar event.
- [ ] Confirm both parents see the same plan and ownership is a name, not 'us'.
- [ ] Evidence for sports practice changes: verification routine is present and checked at the source: Practice change log with acknowledgement.
- [ ] Inputs for sports practice changes: verification routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in sports practice changes: verification routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Photos and details of children are never posted or forwarded by the agent to any group or service.
- Signing, sending, paying, and confirming stay with the parent; the agent surfaces and reminds, it does not act for the child.
- Fambot-specific, applied to sports practice changes: verification routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.

## Capability grounding

For sports practice changes: verification routine (verification routine work centred on sports practice changes), this skill rests on documented Fambot capability: key dates surfaced ready to add to calendar in one click, a tomorrow/week-ahead family calendar view with check-off and assignment, and schedule-change detection with push notification; calendar sync/update only with permission (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
