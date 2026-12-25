---
name: phone-answering-script
description: "Phone Answering Script skill."
---

# Lindy — Phone answering script

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Calls to Lindy's own number need a bounded script. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Opening line
- what it may answer
- message-taking fields
- transfer rules

## Workflow

1. Greet and identify as an AI assistant where required
2. Answer only from the approved FAQ
3. Take name, number, reason, urgency for everything else
4. Summarise each call to the owner immediately

## Guardrail

State clearly what it cannot do; never improvise prices or availability on a call.

## Evidence of done

Call summary per call with caller details and outcome. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Phone credits run per minute (documented from 25 credits/minute plus number rental); long small talk is a cost.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Concrete case: a household job with a fixed deadline, two quotes that are not directly comparable, and a decision that must weigh total cost, availability and who is actually trusted to do the work.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Opening line.
- What it may answer.
- Message-taking fields.
- Transfer rules.

The ask, stated plainly: "Calls to Lindy's own number need a bounded script." — with a ceiling of $60 where money is involved, a decision needed before the end of the month, and Tuesday as the hard deadline.

Lindy works the reversible steps first — in this skill that includes: take name, number, reason, urgency for everything else. It reports options and evidence before any committing step, not after.

Approval moment: State clearly what it cannot do; never improvise prices or availability on a call. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Call summary per call with caller details and outcome. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Phone credits run per minute (documented from 25 credits/minute plus number rental); long small talk is a cost. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Quote excludes the expensive part.** The headline price omits parts, call-out fees, disposal or VAT, and the real total surfaces on the day. Recovery: require itemised written quotes on the same scope before choosing, and agree what happens if extra work is found.
- **Unvetted provider given access.** A booking hands keys, codes or unsupervised home access to someone never checked. Recovery: verify identity, reviews and insurance yourself, limit access to the job window, and change codes afterwards.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: call summary per call with caller details and outcome.
- [ ] Approval gate respected: state clearly what it cannot do; never improvise prices or availability on a call. Confirm the approval you gave matches what was actually executed.
- [ ] Payment made matches the agreed stage (deposit vs completion) and amount.
- [ ] Written confirmation shows scope, total price, date/time and cancellation terms.
- [ ] Provider identity/credentials were checked in a source independent of the agent's summary.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Deposits and payments follow written quotes; large upfront payments to unverified providers are refused.
- Children, pets and vulnerable household members' details are shared only where the booking genuinely needs them.
- Home access (keys, codes, alarm details) is granted narrowly, time-boxed, and never stored in chat or shared notes.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Phone calls on its own number: answering, messages, booking meetings, making calls". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
