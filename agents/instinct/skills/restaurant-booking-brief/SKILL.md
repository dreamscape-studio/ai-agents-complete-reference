---
name: restaurant-booking-brief
description: "Instinct skill: Restaurant booking brief. You want a table for a small party without spending your evening on booking sites or hold music."
---

# Instinct skill: Restaurant booking brief

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You want a table for a small party without spending your evening on booking sites or hold music.

## Inputs to gather first

- Cuisine or named venues
- Date and earliest/latest seating
- Party size
- Neighbourhood or travel limit
- Budget per person

## Workflow

1. Send one text naming the outcome, window, and party size
2. Ask for up to three real options with times before anything is confirmed
3. Approve one option explicitly
4. Request the confirmation reference and cancellation terms in the same reply thread

## Approval gate

No confirmation is final until you approve the specific venue and time; any deposit or prepayment needs a separate yes with the total shown.

## Evidence of done

A confirmed table with venue, date, time, party size, and confirmation reference, or the two closest alternatives if nothing fits

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.
## Worked example

Concrete case: a table for four on a Friday evening, one guest with a serious allergy, a per-person budget the host does not want exceeded, and a fallback time window if the first choice is full.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Cuisine or named venues.
- Date and earliest/latest seating.
- Party size.
- Neighbourhood or travel limit.
- Budget per person.

The ask, stated plainly: "You want a table for a small party without spending your evening on booking sites or hold music." — with a ceiling of £180 where money is involved, a decision needed today, and Friday as the hard deadline.

Instinct works the reversible steps first — in this skill that includes: approve one option explicitly. It reports options and evidence before any committing step, not after.

Approval moment: No confirmation is final until you approve the specific venue and time; any deposit or prepayment needs a separate yes with the total shown. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: A confirmed table with venue, date, time, party size, and confirmation reference, or the two closest alternatives if nothing fits. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **No-show or late-cancel fee surprise.** The venue's cancellation window passed while the plan was still being negotiated. Recovery: record the free-cancellation deadline at booking time and set the decision point before it, not after.
- **Booking made for the wrong party size or date.** The confirmation quietly differs from the brief (two covers instead of four, next week instead of this). Recovery: read the venue's own confirmation back against the brief, correct it directly with the venue, and do not rely on the agent's paraphrase.
- **Allergy note dropped in transmission.** The dietary constraint was in the brief but never reached the venue's booking notes. Recovery: contact the venue, get the allergy recorded on the reservation itself, and re-confirm on arrival — a chat summary is not a kitchen instruction.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: A confirmed table with venue, date, time, party size, and confirmation reference, or the two closest alternatives if nothing fits.
- [ ] Approval gate respected: no confirmation is final until you approve the specific venue and time; any deposit or prepayment needs a separate yes with the total shown. Confirm the approval you gave matches what was actually executed.
- [ ] The venue's confirmation shows date, time, party size and the allergy/constraint note.
- [ ] The cancellation deadline and any no-show fee are written down with the booking reference.
- [ ] The total expected spend fits the stated per-person budget including service.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Card guarantees for no-show fees are approved explicitly with the fee amount shown; no open-ended card hold is authorised by a vague 'book it'.
- Guest names and contact details shared with the venue are limited to what the booking needs.
- Allergy and medical dietary needs are stated to the venue verbatim and confirmed on the reservation; the agent never softens them into a preference.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

This skill rests on documented Instinct capabilities in [capabilities](../../capabilities.md): "Book restaurant tables and plan trips". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: general availability is NOT VERIFIED (access has been invite/waitlist controlled).

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
