---
name: folk-subscription-watch-coordination-routine
description: "Subscription and Money Watching: Coordination Routine for Folk, grounded in documented capabilities checked 2026-12-25."
---

# Subscription and Money Watching: Coordination Routine

[Folk overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for coordination routine work centred on subscription and money watching. Documented basis: subscription watching was reported; bank link is read-only. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Subscriptions to watch and renewal dates
- Alert lead time
- Cancellation authority (yours)
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. List subscriptions from bank transactions together
2. Set alerts before renewal charges
3. Cancel yourself through the merchant

## Guardrails specific to this skill
- Design against: A renewal charged before the alert arrived.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Cancelling or paying subscriptions stays with you. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Renewal alert log matched to charges. Check it against the source system, not against Folk's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A renewal charged before the alert arrived.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.


## Worked example

**Input.** You message Folk: "Watch this for me: coordination routine work centred on subscription and money watching. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on the evening before 31 March or when I say stop. Quiet hours always apply."

**Run.** For coordination routine work centred on subscription and money watching, Folk works the skill in order: (1) List subscriptions from bank transactions together; (2) Set alerts before renewal charges; (3) Cancel yourself through the merchant. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (coordination routine work centred on subscription and money watching), plus a plain statement of anything still open. That matches this skill's evidence bar: Renewal alert log matched to charges. Check it against the source system, not against Folk's own summary of itself.

## Failure modes and recovery

- **A renewal charged before the alert arrived — the named risk for subscription and money watching: coordination routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **A recurring charge renews during the watch window because the reminder arrived after the billing date.** Recovery: Set the alert at least one billing cycle early and record the cancel-by date, not just the charge date.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in subscription and money watching: coordination routine, that means 'coordination routine work centred on subscription and money watching' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Evidence for subscription and money watching: coordination routine is present and checked at the source: Renewal alert log matched to charges.
- [ ] Inputs for subscription and money watching: coordination routine were confirmed before starting, in particular: Subscriptions to watch and renewal dates.
- [ ] The approval gate held: nothing in subscription and money watching: coordination routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Folk-specific, applied to subscription and money watching: coordination routine: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.

## Capability grounding

For subscription and money watching: coordination routine (coordination routine work centred on subscription and money watching), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'coordination routine work centred on subscription and money watching' with a low-stakes run before relying on it.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
