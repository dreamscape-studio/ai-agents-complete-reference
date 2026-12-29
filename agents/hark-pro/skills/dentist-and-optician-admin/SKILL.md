---
name: hark-pro-dentist-and-optician-admin
description: "Dentist and optician admin with Hark Pro: coordinating dental and optical appointments, recalls and claims."
---

# Dentist and optician admin — Hark Pro skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when coordinating dental and optical appointments, recalls and claims. It is grounded in Hark Pro's documented surfaces: Handoff cloud browser, Projects, Panels, Action Buttons, persistent memory, the encrypted vault, Slack and iMessage/RCS surfaces, and approval checks. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for coordinating dental and optical appointments, recalls and claims in one sentence, with deadline and timezone
- Source records or links Hark Pro should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the appointment and claim record will be filed outside Hark Pro

## Steps

1. Prepare the inputs below and state the goal for coordinating dental and optical appointments, recalls and claims in one sentence with its deadline and ceiling.
2. Let Hark Pro do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the appointment and claim record in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before sharing medical history beyond booking needs. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the appointment and claim record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.
- Whether Hark Pro supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is sharing medical history beyond booking needs; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a routine appointment cycle: one booking to move, one refill or check-up falling due inside the same fortnight, and a hard constraint that nothing clinical is decided by the agent.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal for coordinating dental and optical appointments, recalls and claims in one sentence, with deadline and timezone.
- Source records or links Hark Pro should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the appointment and claim record will be filed outside Hark Pro.

You state the outcome in one sentence — "Use this when coordinating dental and optical appointments, recalls and claims." — plus the bounds: $150 ceiling where spend applies, decision today, nothing committed after Friday without a fresh yes.

Hark Pro works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before sharing medical history beyond booking needs. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the appointment and claim record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Administrative drift into advice.** A scheduling or refill task slides into interpreting symptoms, results or dosage. Recovery: cut the task back to dates, bookings and paperwork, and route every clinical question to the clinician or pharmacist directly.
- **Reminder sent to the wrong channel.** A health reminder lands in a shared inbox or family thread. Recovery: move health notifications to a private channel, delete the exposed message where the platform allows, and record the channel rule before the next cycle.
- **Wrong-patient or wrong-record match.** Similar names or a shared family account make the agent act on the wrong record. Recovery: stop, confirm the exact person and record in the source system yourself, and re-run only the administrative step — never let a corrected guess carry clinical details with it.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the appointment and claim record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before sharing medical history beyond booking needs. Confirm the approval you gave matches what was actually executed.
- [ ] No clinical content was generated, altered or forwarded beyond what you supplied.
- [ ] Reminders are addressed to a private channel you control.
- [ ] The appointment/refill exists in the provider's own system under the correct person, date and time — not only in the agent's summary.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Health details stay in the narrowest channel available; nothing clinical goes into shared threads, group chats or broadly connected tools.
- Where a signed BAA or equivalent health-data agreement is required and absent, treat health-data handling as NOT VERIFIED and keep identifiable details out.
- Administrative only: bookings, reminders, refills paperwork and record retrieval — never diagnosis, triage, dosage or interpretation of results.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

No single documented capability in [capabilities](../../capabilities.md) maps cleanly onto this exact skill, so treat the fit as NOT VERIFIED: confirm the surface exists on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: independent verification of computer-use performance claims is NOT VERIFIED.

Skill-specific limit already recorded above: Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.

## Related

- [All Hark Pro skills](../README.md)
- [Hark Pro overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
