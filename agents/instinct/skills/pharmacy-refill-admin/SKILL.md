---
name: instinct-pharmacy-refill-admin
description: "Pharmacy refill admin with Instinct: coordinating prescription refill reminders and pickup."
---

# Pharmacy refill admin — Instinct skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when coordinating prescription refill reminders and pickup. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for coordinating prescription refill reminders and pickup in one sentence, with deadline and timezone
- Source records or links Instinct should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the refill record with due dates will be filed outside Instinct

## Steps

1. Prepare the inputs below and state the goal for coordinating prescription refill reminders and pickup in one sentence with its deadline and ceiling.
2. Let Instinct do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the refill record with due dates in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before sharing medical details beyond pickup. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the refill record with due dates exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is sharing medical details beyond pickup; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Take a concrete case — a routine appointment cycle: one booking to move, one refill or check-up falling due inside the same fortnight, and a hard constraint that nothing clinical is decided by the agent.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- The goal for coordinating prescription refill reminders and pickup in one sentence, with deadline and timezone.
- Source records or links Instinct should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the refill record with due dates will be filed outside Instinct.

The ask, stated plainly: "Use this when coordinating prescription refill reminders and pickup." — with a ceiling of £250 where money is involved, a decision needed by the end of the week, and Saturday as the hard deadline.

Instinct works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before sharing medical details beyond pickup. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the refill record with due dates exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Administrative drift into advice.** A scheduling or refill task slides into interpreting symptoms, results or dosage. Recovery: cut the task back to dates, bookings and paperwork, and route every clinical question to the clinician or pharmacist directly.
- **Reminder sent to the wrong channel.** A health reminder lands in a shared inbox or family thread. Recovery: move health notifications to a private channel, delete the exposed message where the platform allows, and record the channel rule before the next cycle.
- **Wrong-patient or wrong-record match.** Similar names or a shared family account make the agent act on the wrong record. Recovery: stop, confirm the exact person and record in the source system yourself, and re-run only the administrative step — never let a corrected guess carry clinical details with it.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the refill record with due dates exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before sharing medical details beyond pickup. Confirm the approval you gave matches what was actually executed.
- [ ] The appointment/refill exists in the provider's own system under the correct person, date and time — not only in the agent's summary.
- [ ] No clinical content was generated, altered or forwarded beyond what you supplied.
- [ ] Reminders are addressed to a private channel you control.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Where a signed BAA or equivalent health-data agreement is required and absent, treat health-data handling as NOT VERIFIED and keep identifiable details out.
- Administrative only: bookings, reminders, refills paperwork and record retrieval — never diagnosis, triage, dosage or interpretation of results.
- Health details stay in the narrowest channel available; nothing clinical goes into shared threads, group chats or broadly connected tools.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

No single documented capability in [capabilities](../../capabilities.md) maps cleanly onto this exact skill, so treat the fit as NOT VERIFIED: confirm the surface exists on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: general availability is NOT VERIFIED (access has been invite/waitlist controlled).

Skill-specific limit already recorded above: General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.

## Related

- [All Instinct skills](../README.md)
- [Instinct overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
