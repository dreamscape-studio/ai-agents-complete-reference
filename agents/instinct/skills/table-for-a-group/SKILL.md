---
name: table-for-a-group
description: "Instinct skill: Booking a table for a group. Six or more people, where deposits, set menus, and minimum spends appear."
---

# Instinct skill: Booking a table for a group

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Six or more people, where deposits, set menus, and minimum spends appear.

## Inputs to gather first

- Headcount and how firm it is
- Per-person ceiling
- Deposit tolerance
- Accessibility needs
- Who pays

## Workflow

1. State firm vs expected headcount so the venue is not misled
2. Ask Instinct to surface deposit, set-menu, and minimum-spend terms before booking
3. Confirm the cancellation deadline for reducing numbers
4. Get the group-booking contact name

## Approval gate

Approve any deposit personally; a group deposit is a purchase, and Instinct checks before purchases, so use that pause to re-read the terms.

## Evidence of done

Group reservation with deposit terms, menu constraints, and the date by which numbers can change

## Instinct-specific notes

Restaurant booking is a documented Instinct capability. Availability at a specific venue is never guaranteed by that claim: require the venue name, date, time, party size, and any confirmation reference in the reply, and verify against the venue or its booking message before travelling.
## Worked example

Take a concrete case — a table for four on a Friday evening, one guest with a serious allergy, a per-person budget the host does not want exceeded, and a fallback time window if the first choice is full.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Headcount and how firm it is.
- Per-person ceiling.
- Deposit tolerance.
- Accessibility needs.
- Who pays.

The ask, stated plainly: "Six or more people, where deposits, set menus, and minimum spends appear." — with a ceiling of $150 where money is involved, a decision needed by the end of the week, and Friday as the hard deadline.

Instinct works the reversible steps first — in this skill that includes: confirm the cancellation deadline for reducing numbers. It reports options and evidence before any committing step, not after.

Approval moment: Approve any deposit personally; a group deposit is a purchase, and Instinct checks before purchases, so use that pause to re-read the terms. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Group reservation with deposit terms, menu constraints, and the date by which numbers can change. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Booking made for the wrong party size or date.** The confirmation quietly differs from the brief (two covers instead of four, next week instead of this). Recovery: read the venue's own confirmation back against the brief, correct it directly with the venue, and do not rely on the agent's paraphrase.
- **Allergy note dropped in transmission.** The dietary constraint was in the brief but never reached the venue's booking notes. Recovery: contact the venue, get the allergy recorded on the reservation itself, and re-confirm on arrival — a chat summary is not a kitchen instruction.
- **No-show or late-cancel fee surprise.** The venue's cancellation window passed while the plan was still being negotiated. Recovery: record the free-cancellation deadline at booking time and set the decision point before it, not after.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: group reservation with deposit terms, menu constraints, and the date by which numbers can change.
- [ ] Approval gate respected: approve any deposit personally; a group deposit is a purchase, and Instinct checks before purchases, so use that pause to re-read the terms. Confirm the approval you gave matches what was actually executed.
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
