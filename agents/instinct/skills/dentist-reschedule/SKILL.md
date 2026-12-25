---
name: dentist-reschedule
description: "Instinct skill: Rescheduling a dentist appointment. An appointment must move without losing your place in a busy practice."
---

# Instinct skill: Rescheduling a dentist appointment

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

An appointment must move without losing your place in a busy practice.

## Inputs to gather first

- Current appointment
- Acceptable new windows
- Treatment type and length
- Urgency

## Workflow

1. Give windows, not a single slot, so the practice can actually fit you
2. Ask Instinct to secure the new time before releasing the old
3. Confirm the appointment length still matches the treatment
4. Update your calendar and reminder

## Approval gate

If the practice charges for late changes, approve the fee before the move, not after.

## Evidence of done

New appointment confirmed by the practice, old slot released, calendar updated

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.
## Worked example

Take a concrete case — a routine appointment cycle: one booking to move, one refill or check-up falling due inside the same fortnight, and a hard constraint that nothing clinical is decided by the agent.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Current appointment.
- Acceptable new windows.
- Treatment type and length.
- Urgency.

You state the outcome in one sentence — "An appointment must move without losing your place in a busy practice." — plus the bounds: £40 ceiling where spend applies, decision by the end of the week, nothing committed after Tuesday without a fresh yes.

Instinct works the reversible steps first — in this skill that includes: confirm the appointment length still matches the treatment. It reports options and evidence before any committing step, not after.

Approval moment: If the practice charges for late changes, approve the fee before the move, not after. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: New appointment confirmed by the practice, old slot released, calendar updated. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Administrative drift into advice.** A scheduling or refill task slides into interpreting symptoms, results or dosage. Recovery: cut the task back to dates, bookings and paperwork, and route every clinical question to the clinician or pharmacist directly.
- **Reminder sent to the wrong channel.** A health reminder lands in a shared inbox or family thread. Recovery: move health notifications to a private channel, delete the exposed message where the platform allows, and record the channel rule before the next cycle.
- **Wrong-patient or wrong-record match.** Similar names or a shared family account make the agent act on the wrong record. Recovery: stop, confirm the exact person and record in the source system yourself, and re-run only the administrative step — never let a corrected guess carry clinical details with it.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: new appointment confirmed by the practice, old slot released, calendar updated.
- [ ] Approval gate respected: if the practice charges for late changes, approve the fee before the move, not after. Confirm the approval you gave matches what was actually executed.
- [ ] No clinical content was generated, altered or forwarded beyond what you supplied.
- [ ] Reminders are addressed to a private channel you control.
- [ ] The appointment/refill exists in the provider's own system under the correct person, date and time — not only in the agent's summary.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Administrative only: bookings, reminders, refills paperwork and record retrieval — never diagnosis, triage, dosage or interpretation of results.
- Health details stay in the narrowest channel available; nothing clinical goes into shared threads, group chats or broadly connected tools.
- Where a signed BAA or equivalent health-data agreement is required and absent, treat health-data handling as NOT VERIFIED and keep identifiable details out.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: future pricing is unpublished, so the long-run cost of this delegation is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
