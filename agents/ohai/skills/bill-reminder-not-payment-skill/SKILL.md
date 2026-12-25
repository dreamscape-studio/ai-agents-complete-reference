---
name: ohai-bill-reminder-not-payment-skill
description: Bill reminder, not payment discipline with Ohai. Use when the deliverable is a bill due date tracked as a reminder while a human pays and the approval gate must stay human.
---

# Bill reminder, not payment discipline (Ohai)

[Ohai overview](../../README.md) | [All Ohai skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever bill reminder, not payment lands on you and the deliverable is a bill due date tracked as a reminder while a human pays.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a bill photo or forwarded email
- Deliverable: a bill due date tracked as a reminder while a human pays
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: payment confirmation kept from the bank, not from Ohai

## Steps

1. State the outcome in one sentence: a bill due date tracked as a reminder while a human pays, from a bill photo or forwarded email, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify payment confirmation kept from the bank, not from Ohai.
4. Approve the exact action only; treat assuming Ohai paid a bill it only reminded about as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For bill reminder, not payment specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is assuming Ohai paid a bill it only reminded about. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Payment confirmation kept from the bank, not from Ohai.
- The deliverable itself (a bill due date tracked as a reminder while a human pays) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Booking appointments, paying bills or other external transactions are NOT VERIFIED as current capabilities, so payment stays human.
- Shared household calendars and family task coordination are Premium features, and pricing scales by number of people.
- Web as a full product surface is NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a EUR 9.99 charge from a vendor you half-recognise, due Thursday, with the receipt sitting in email. The job is a bill due date tracked as a reminder while a human pays. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: a bill photo or forwarded email, opened and checked before the request is sent
- Plus, stated up front: the exact amount, currency, due date and the account it would leave.

Request: "A bill due date tracked as a reminder while a human pays. Constraints: the exact amount, currency, due date and the account it would leave. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Payment confirmation kept from the bank, not from Ohai, produced for the Thursday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — assuming Ohai paid a bill it only reminded about.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The amount in the summary is rounded or in the wrong currency, so approval is given for a different sum than the one charged.** Recovery: stop before approving, demand the unrounded figure with currency and fees itemised, and re-approve only the corrected total.
- **A recurring charge is treated as one-off, so cancelling or approving once silently repeats next cycle.** Recovery: ask explicitly whether it renews, on what date, and record the renewal date in your own calendar before deciding.
- **The agent reports success from its own summary while the provider still shows the charge pending or failed.** Recovery: check the provider or bank view directly; treat the task as open until the provider-side status matches.

## Verification checklist

- [ ] The evidence this skill promises actually exists: payment confirmation kept from the bank, not from Ohai.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify payment confirmation kept from the bank, not from Ohai".
- [ ] The amount, currency and recipient match the source document digit for digit.
- [ ] Whether the charge recurs, and its next date, is stated explicitly.
- [ ] The provider-side record (bank, store or billing page) shows the same status the agent reported.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Never approve a payment whose total, currency and recipient are not all shown in the same prompt.
- Set a hard ceiling for this skill in advance; anything above it is decided by you outside the chat, not negotiated inside it.
- Card numbers, bank logins and one-time codes never enter the conversation, even if the agent asks to 'just confirm' them.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Ohai capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
## Related

- [Ohai overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
