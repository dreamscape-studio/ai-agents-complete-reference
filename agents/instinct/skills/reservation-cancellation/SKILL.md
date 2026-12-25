---
name: reservation-cancellation
description: "Instinct skill: Cancelling a reservation cleanly. You cannot go, and a no-show fee or a burned relationship with the venue is at stake."
---

# Instinct skill: Cancelling a reservation cleanly

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You cannot go, and a no-show fee or a burned relationship with the venue is at stake.

## Inputs to gather first

- Confirmation reference
- Cancellation deadline
- Deposit paid and refund terms

## Workflow

1. Ask for cancellation before the deadline, not at it
2. Require written cancellation confirmation
3. Ask explicitly whether any fee was charged or deposit retained
4. Keep the confirmation outside the chat

## Approval gate

Do not accept 'cancelled' without evidence; the evidence is what defeats a later no-show charge.

## Evidence of done

Cancellation confirmation with fee/refund outcome stated in writing

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.
## Worked example

Take a concrete case — a table for four on a Friday evening, one guest with a serious allergy, a per-person budget the host does not want exceeded, and a fallback time window if the first choice is full.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Confirmation reference.
- Cancellation deadline.
- Deposit paid and refund terms.

You state the outcome in one sentence — "You cannot go, and a no-show fee or a burned relationship with the venue is at stake." — plus the bounds: £75 ceiling where spend applies, decision by the end of the week, nothing committed after Monday without a fresh yes.

Instinct works the reversible steps first — in this skill that includes: ask explicitly whether any fee was charged or deposit retained. It reports options and evidence before any committing step, not after.

Approval moment: Do not accept 'cancelled' without evidence; the evidence is what defeats a later no-show charge. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Cancellation confirmation with fee/refund outcome stated in writing. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Booking made for the wrong party size or date.** The confirmation quietly differs from the brief (two covers instead of four, next week instead of this). Recovery: read the venue's own confirmation back against the brief, correct it directly with the venue, and do not rely on the agent's paraphrase.
- **Allergy note dropped in transmission.** The dietary constraint was in the brief but never reached the venue's booking notes. Recovery: contact the venue, get the allergy recorded on the reservation itself, and re-confirm on arrival — a chat summary is not a kitchen instruction.
- **No-show or late-cancel fee surprise.** The venue's cancellation window passed while the plan was still being negotiated. Recovery: record the free-cancellation deadline at booking time and set the decision point before it, not after.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: cancellation confirmation with fee/refund outcome stated in writing.
- [ ] Approval gate respected: do not accept 'cancelled' without evidence; the evidence is what defeats a later no-show charge. Confirm the approval you gave matches what was actually executed.
- [ ] The total expected spend fits the stated per-person budget including service.
- [ ] The venue's confirmation shows date, time, party size and the allergy/constraint note.
- [ ] The cancellation deadline and any no-show fee are written down with the booking reference.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Allergy and medical dietary needs are stated to the venue verbatim and confirmed on the reservation; the agent never softens them into a preference.
- Card guarantees for no-show fees are approved explicitly with the fee amount shown; no open-ended card hold is authorised by a vague 'book it'.
- Guest names and contact details shared with the venue are limited to what the booking needs.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Restaurant booking is a documented Instinct capability. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: general availability is NOT VERIFIED (access has been invite/waitlist controlled).

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
