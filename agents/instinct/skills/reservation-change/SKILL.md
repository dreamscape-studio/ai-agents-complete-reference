---
name: reservation-change
description: "Instinct skill: Changing a reservation. Plans move and an existing booking must shift without being lost."
---

# Instinct skill: Changing a reservation

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Plans move and an existing booking must shift without being lost.

## Inputs to gather first

- Current confirmation reference
- New date/time window
- Party-size change
- Latest acceptable alternative

## Workflow

1. Give the existing reference so the original is amended, not duplicated
2. Ask Instinct to confirm the old slot is released only after the new one is secured
3. Require the updated reference and any fee
4. Check the change in the venue's own message

## Approval gate

If the change triggers a fee or a new deposit, approve the amount before the change is made.

## Evidence of done

Amended booking with new reference and confirmation the old slot was cancelled

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.
## Worked example

Worked through one real-shaped case: a table for four on a Friday evening, one guest with a serious allergy, a per-person budget the host does not want exceeded, and a fallback time window if the first choice is full.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Current confirmation reference.
- New date/time window.
- Party-size change.
- Latest acceptable alternative.

The instruction names the outcome ("Plans move and an existing booking must shift without being lost."), the ceiling (£120 where money applies), the decision point (within 48 hours) and the deadline (Saturday).

Instinct works the reversible steps first — in this skill that includes: require the updated reference and any fee. It reports options and evidence before any committing step, not after.

Approval moment: If the change triggers a fee or a new deposit, approve the amount before the change is made. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Amended booking with new reference and confirmation the old slot was cancelled. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Allergy note dropped in transmission.** The dietary constraint was in the brief but never reached the venue's booking notes. Recovery: contact the venue, get the allergy recorded on the reservation itself, and re-confirm on arrival — a chat summary is not a kitchen instruction.
- **No-show or late-cancel fee surprise.** The venue's cancellation window passed while the plan was still being negotiated. Recovery: record the free-cancellation deadline at booking time and set the decision point before it, not after.
- **Booking made for the wrong party size or date.** The confirmation quietly differs from the brief (two covers instead of four, next week instead of this). Recovery: read the venue's own confirmation back against the brief, correct it directly with the venue, and do not rely on the agent's paraphrase.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: amended booking with new reference and confirmation the old slot was cancelled.
- [ ] Approval gate respected: if the change triggers a fee or a new deposit, approve the amount before the change is made. Confirm the approval you gave matches what was actually executed.
- [ ] The cancellation deadline and any no-show fee are written down with the booking reference.
- [ ] The total expected spend fits the stated per-person budget including service.
- [ ] The venue's confirmation shows date, time, party size and the allergy/constraint note.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Allergy and medical dietary needs are stated to the venue verbatim and confirmed on the reservation; the agent never softens them into a preference.
- Card guarantees for no-show fees are approved explicitly with the fee amount shown; no open-ended card hold is authorised by a vague 'book it'.
- Guest names and contact details shared with the venue are limited to what the booking needs.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Restaurant booking is a documented Instinct capability. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: future pricing is unpublished, so the long-run cost of this delegation is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
