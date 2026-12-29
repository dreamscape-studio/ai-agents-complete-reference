---
name: folk-flight-price-tracking-onboarding-routine
description: "Flight and Price Tracking: Onboarding Routine for Folk, grounded in documented capabilities checked 2026-12-25."
---

# Flight and Price Tracking: Onboarding Routine

[Folk overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for onboarding routine work centred on flight and price tracking. Documented basis: flight and price tracking were reported earlier in 2026; today NOT VERIFIED. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Route, dates and target price
- Alert threshold and expiry
- Booking authority
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Test whether tracking works on your account
2. Verify alerts against live fares
3. Decide booking authority before an alert fires

## Guardrails specific to this skill
- Design against: Booking from a stale fare alert.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Booking waits for your yes on final total and terms. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Alert matched to live fare with timestamp. Check it against the source system, not against Folk's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Booking from a stale fare alert.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.


## Worked example

**Input.** You message Folk: "Watch this for me: onboarding routine work centred on flight and price tracking. Ceiling is $75 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by Saturday 04 September evening."

**Run.** For onboarding routine work centred on flight and price tracking, Folk works the skill in order: (1) Test whether tracking works on your account; (2) Verify alerts against live fares; (3) Decide booking authority before an alert fires. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of $75 with fees shown separately, plus the source link or receipt, tied to this job (onboarding routine work centred on flight and price tracking), plus a plain statement of anything still open. That matches this skill's evidence bar: Alert matched to live fare with timestamp. Check it against the source system, not against Folk's own summary of itself.

## Failure modes and recovery

- **Booking from a stale fare alert — the named risk for flight and price tracking: onboarding routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A 'free' tier quietly converts to paid because the trial end was never recorded.** Recovery: Record trial end and cancel-by dates at sign-up; alert before conversion, not after the charge.
- **Times are quoted in the wrong timezone, so a departure, check-in, or cancellation deadline is misread by hours.** Recovery: Restate every time with its timezone and city, and cross-check against the airline/venue source before relying on it.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in flight and price tracking: onboarding routine, that means 'onboarding routine work centred on flight and price tracking' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Recompute the total yourself from the source page or receipt, including fees and renewal terms.
- [ ] Confirm the amount, currency, and billing date match the artifact, not just the agent's summary.
- [ ] Evidence for flight and price tracking: onboarding routine is present and checked at the source: Alert matched to live fare with timestamp.
- [ ] Inputs for flight and price tracking: onboarding routine were confirmed before starting, in particular: Route, dates and target price.
- [ ] The approval gate held: nothing in flight and price tracking: onboarding routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Set one monthly ceiling that counts plan price, credits/top-ups, and purchases together, not three separate budgets.
- Never paste full card numbers, one-time codes, or bank logins into chat; use official connect flows only, preferring read-only access.
- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.
- Folk-specific, applied to flight and price tracking: onboarding routine: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Booking, cancelling, or changing a reservation in your name waits for your explicit yes on the exact option and total.

## Capability grounding

For flight and price tracking: onboarding routine (onboarding routine work centred on flight and price tracking), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'onboarding routine work centred on flight and price tracking' with a low-stakes run before relying on it.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
