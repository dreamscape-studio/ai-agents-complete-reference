---
name: hark-pro-library-and-reservations
description: "Library reservations with Hark Pro: managing library reservations, renewals and fines via Handoff."
---

# Library reservations — Hark Pro skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when managing library reservations, renewals and fines via Handoff. It is grounded in Hark Pro's documented surfaces: Handoff cloud browser, Projects, Panels, Action Buttons, persistent memory, the encrypted vault, Slack and iMessage/RCS surfaces, and approval checks. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for managing library reservations, renewals and fines via Handoff in one sentence, with deadline and timezone
- Source records or links Hark Pro should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the reservations list with due dates will be filed outside Hark Pro

## Steps

1. Prepare the inputs below and state the goal for managing library reservations, renewals and fines via Handoff in one sentence with its deadline and ceiling.
2. Let Hark Pro do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the reservations list with due dates in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before paying fines you have not verified. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the reservations list with due dates exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.
- Whether Hark Pro supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is paying fines you have not verified; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Concrete case: a table for four on a Friday evening, one guest with a serious allergy, a per-person budget the host does not want exceeded, and a fallback time window if the first choice is full.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal for managing library reservations, renewals and fines via Handoff in one sentence, with deadline and timezone.
- Source records or links Hark Pro should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the reservations list with due dates will be filed outside Hark Pro.

The instruction names the outcome ("Use this when managing library reservations, renewals and fines via Handoff."), the ceiling ($60 where money applies), the decision point (by the end of the week) and the deadline (Friday).

Hark Pro works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before paying fines you have not verified. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the reservations list with due dates exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **No-show or late-cancel fee surprise.** The venue's cancellation window passed while the plan was still being negotiated. Recovery: record the free-cancellation deadline at booking time and set the decision point before it, not after.
- **Booking made for the wrong party size or date.** The confirmation quietly differs from the brief (two covers instead of four, next week instead of this). Recovery: read the venue's own confirmation back against the brief, correct it directly with the venue, and do not rely on the agent's paraphrase.
- **Allergy note dropped in transmission.** The dietary constraint was in the brief but never reached the venue's booking notes. Recovery: contact the venue, get the allergy recorded on the reservation itself, and re-confirm on arrival — a chat summary is not a kitchen instruction.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the reservations list with due dates exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before paying fines you have not verified. Confirm the approval you gave matches what was actually executed.
- [ ] The venue's confirmation shows date, time, party size and the allergy/constraint note.
- [ ] The cancellation deadline and any no-show fee are written down with the booking reference.
- [ ] The total expected spend fits the stated per-person budget including service.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Guest names and contact details shared with the venue are limited to what the booking needs.
- Allergy and medical dietary needs are stated to the venue verbatim and confirmed on the reservation; the agent never softens them into a preference.
- Card guarantees for no-show fees are approved explicitly with the fee amount shown; no open-ended card hold is authorised by a vague 'book it'.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

No single documented capability in [capabilities](../../capabilities.md) maps cleanly onto this exact skill, so treat the fit as NOT VERIFIED: confirm the surface exists on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: independent verification of computer-use performance claims is NOT VERIFIED.

Skill-specific limit already recorded above: Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.

## Related

- [All Hark Pro skills](../README.md)
- [Hark Pro overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
