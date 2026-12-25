---
name: phone-booking-calls
description: "Phone Booking Calls skill."
---

# Lindy — Phone booking calls

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Callers want to book, reschedule, or cancel by phone. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Calendar rules
- identity check
- confirmation method

## Workflow

1. Verify identity with the agreed check before changing a booking
2. Offer real slots from the calendar only
3. Confirm date, time, timezone aloud
4. Send written confirmation after the call

## Guardrail

No booking changes for a caller who fails the identity check; take a message instead.

## Evidence of done

Booking reference and confirmation sent. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Spoken times mishear easily; repeat back digits and dates.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Concrete case: a household job with a fixed deadline, two quotes that are not directly comparable, and a decision that must weigh total cost, availability and who is actually trusted to do the work.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Calendar rules.
- Identity check.
- Confirmation method.

You state the outcome in one sentence — "Callers want to book, reschedule, or cancel by phone." — plus the bounds: £40 ceiling where spend applies, decision inside ten days, nothing committed after Tuesday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: confirm date, time, timezone aloud. It reports options and evidence before any committing step, not after.

Approval moment: No booking changes for a caller who fails the identity check; take a message instead. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Booking reference and confirmation sent. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Spoken times mishear easily; repeat back digits and dates. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Quote excludes the expensive part.** The headline price omits parts, call-out fees, disposal or VAT, and the real total surfaces on the day. Recovery: require itemised written quotes on the same scope before choosing, and agree what happens if extra work is found.
- **Unvetted provider given access.** A booking hands keys, codes or unsupervised home access to someone never checked. Recovery: verify identity, reviews and insurance yourself, limit access to the job window, and change codes afterwards.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: booking reference and confirmation sent.
- [ ] Approval gate respected: no booking changes for a caller who fails the identity check; take a message instead. Confirm the approval you gave matches what was actually executed.
- [ ] Provider identity/credentials were checked in a source independent of the agent's summary.
- [ ] Payment made matches the agreed stage (deposit vs completion) and amount.
- [ ] Written confirmation shows scope, total price, date/time and cancellation terms.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Home access (keys, codes, alarm details) is granted narrowly, time-boxed, and never stored in chat or shared notes.
- Deposits and payments follow written quotes; large upfront payments to unverified providers are refused.
- Children, pets and vulnerable household members' details are shared only where the booking genuinely needs them.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Phone calls on its own number: answering, messages, booking meetings, making calls". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: official pricing pages conflicted on entry price/credits on the check date, so exact credit cost is NOT VERIFIED until checked in workspace Billing.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
