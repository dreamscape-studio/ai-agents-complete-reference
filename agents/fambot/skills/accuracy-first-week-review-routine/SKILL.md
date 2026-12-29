---
name: fambot-accuracy-first-week-review-routine
description: "First-Week Accuracy Audit: Review Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# First-Week Accuracy Audit: Review Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for review routine work centred on first-week accuracy audit. Documented basis: accuracy is said to improve over the first week; no benchmark is published. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Ground truth: your own inbox scan
- Miss and false-alarm definitions
- Correction replies you send
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Scan the inbox yourself each evening of week one
2. Log misses and false alarms with source emails
3. Send corrections by text reply and watch improvement

## Guardrails specific to this skill
- Design against: Trusting week-one digests for high-stakes deadlines.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
High-stakes items are verified in the source email until accuracy is proven. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Accuracy tally by day with error examples. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Trusting week-one digests for high-stakes deadlines.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Watch this for me: review routine work centred on first-week accuracy audit. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Tuesday 06 July at 12:45 or when I say stop. Quiet hours always apply."

**Run.** For review routine work centred on first-week accuracy audit, Fambot works the skill in order: (1) Scan the inbox yourself each evening of week one; (2) Log misses and false alarms with source emails; (3) Send corrections by text reply and watch improvement. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (review routine work centred on first-week accuracy audit), plus a plain statement of anything still open. That matches this skill's evidence bar: Accuracy tally by day with error examples. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Trusting week-one digests for high-stakes deadlines — the named risk for first-week accuracy audit: review routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The threshold is set on the wrong unit or baseline, so real changes never cross it and noise does.** Recovery: Restate threshold with unit, baseline, and one example that should and should not alert; test both.
- **The brief names activities instead of an outcome, so the task can be 'busy' forever without ever being done.** Recovery: Rewrite the brief as outcome plus evidence of done; if evidence cannot be named, the task is not ready to delegate.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in first-week accuracy audit: review routine, that means 'review routine work centred on first-week accuracy audit' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Evidence for first-week accuracy audit: review routine is present and checked at the source: Accuracy tally by day with error examples.
- [ ] Inputs for first-week accuracy audit: review routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in first-week accuracy audit: review routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Fambot-specific, applied to first-week accuracy audit: review routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.

## Capability grounding

For first-week accuracy audit: review routine (review routine work centred on first-week accuracy audit), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
