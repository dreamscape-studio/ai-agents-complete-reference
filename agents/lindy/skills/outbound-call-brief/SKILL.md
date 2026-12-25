---
name: outbound-call-brief
description: "Outbound Call Brief skill."
---

# Lindy — Outbound call brief

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Lindy makes a call on your behalf. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Purpose
- must-say points
- must-not-promise list
- fallback if voicemail

## Workflow

1. Write the brief before dialling
2. Open with who is calling and why
3. Capture answers verbatim for key fields
4. Report outcome, including refusals, without softening

## Guardrail

Consent and calling-hours rules for outbound calls vary — NOT VERIFIED for your jurisdiction, check before use.

## Evidence of done

Call report with answers and recording/transcript location if any. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

An agent that argues with a refusal creates complaints; one polite close, then stop.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Worked through one real-shaped case: a household job with a fixed deadline, two quotes that are not directly comparable, and a decision that must weigh total cost, availability and who is actually trusted to do the work.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Purpose.
- Must-say points.
- Must-not-promise list.
- Fallback if voicemail.

You state the outcome in one sentence — "Lindy makes a call on your behalf." — plus the bounds: £180 ceiling where spend applies, decision before the end of the month, nothing committed after Thursday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: capture answers verbatim for key fields. It reports options and evidence before any committing step, not after.

Approval moment: Consent and calling-hours rules for outbound calls vary — NOT VERIFIED for your jurisdiction, check before use. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Call report with answers and recording/transcript location if any. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** An agent that argues with a refusal creates complaints; one polite close, then stop. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Quote excludes the expensive part.** The headline price omits parts, call-out fees, disposal or VAT, and the real total surfaces on the day. Recovery: require itemised written quotes on the same scope before choosing, and agree what happens if extra work is found.
- **Unvetted provider given access.** A booking hands keys, codes or unsupervised home access to someone never checked. Recovery: verify identity, reviews and insurance yourself, limit access to the job window, and change codes afterwards.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: call report with answers and recording/transcript location if any.
- [ ] Approval gate respected: consent and calling-hours rules for outbound calls vary — NOT VERIFIED for your jurisdiction, check before use. Confirm the approval you gave matches what was actually executed.
- [ ] Payment made matches the agreed stage (deposit vs completion) and amount.
- [ ] Written confirmation shows scope, total price, date/time and cancellation terms.
- [ ] Provider identity/credentials were checked in a source independent of the agent's summary.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Home access (keys, codes, alarm details) is granted narrowly, time-boxed, and never stored in chat or shared notes.
- Deposits and payments follow written quotes; large upfront payments to unverified providers are refused.
- Children, pets and vulnerable household members' details are shared only where the booking genuinely needs them.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
