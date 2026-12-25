---
name: hark-pro-medical-appointment-admin
description: Handle appointment admin — booking, reminders, forms preparation — without delegating medical judgement.
---

# Medical Appointment Admin (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Handle appointment admin — booking, reminders, forms preparation — without delegating medical judgement.

## Hark surface
Handoff booking and forms. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Provide provider, referral details and acceptable windows
2. Prepare intake forms for your review; symptoms described in your words
3. Reminders include what to bring and fasting instructions if given by the provider

## Approval gate
Sharing health details beyond the provider, or accepting treatment decisions. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Confirmation, preparation notes, forms reviewed by you. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Agent paraphrase altering a symptom description. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a week where two fixed commitments collide, one movable meeting has three possible slots, and a protected block (family time, focus time, quiet hours) must not be traded away silently.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The instruction names the outcome ("Handle appointment admin — booking, reminders, forms preparation — without delegating medical judgement."), the ceiling ($90 where money applies), the decision point (inside ten days) and the deadline (Saturday).

Hark Pro works the reversible steps first — in this skill that includes: prepare intake forms for your review; symptoms described in your words. It reports options and evidence before any committing step, not after.

Approval moment: Sharing health details beyond the provider, or accepting treatment decisions. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Confirmation, preparation notes, forms reviewed by you. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Agent paraphrase altering a symptom description. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Timezone conversion error.** An invite created in one zone displays an hour off for a participant elsewhere. Recovery: restate the event in each participant's local time in the confirmation, and fix the stored zone rather than adding a compensating hour.
- **Silent erosion of protected time.** Small 'just this once' moves eat the quiet hours or focus block the rules were meant to defend. Recovery: restore the block, log the exception explicitly, and make the agent ask before touching protected time again.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: confirmation, preparation notes, forms reviewed by you.
- [ ] Approval gate respected: sharing health details beyond the provider, or accepting treatment decisions. Confirm the approval you gave matches what was actually executed.
- [ ] Everyone affected received the update through the calendar, not only a chat message.
- [ ] The calendar itself (not the summary) shows the final times, zones and attendees for every changed event.
- [ ] No overlaps remain across connected calendars in the affected window.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Calendar details (titles, locations, attendees) are shared only with the people already on the invite.
- Quiet-hours and escalation rules are explicit: what may interrupt, through which channel, and what waits until morning.
- No event is moved, declined or cancelled in someone else's name without approval naming the event and the affected people.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Handoff booking and forms. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: the country availability list is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
