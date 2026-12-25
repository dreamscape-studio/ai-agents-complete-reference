---
name: document-retrieval-brief
description: "Instinct skill: Document retrieval brief. A document exists somewhere in connected storage and you need the right version."
---

# Instinct skill: Document retrieval brief

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A document exists somewhere in connected storage and you need the right version.

## Inputs to gather first

- Document name or topic
- Date range
- Version clues
- What you will do with it

## Workflow

1. Describe identifying details so the right file is found
2. Ask for the document's date and version alongside it
3. Verify it is the final, not a draft, before acting on it
4. Avoid forwarding sensitive documents further than needed

## Approval gate

Connected documents widen the privacy surface; retrieve narrowly and revoke access you no longer use.

## Evidence of done

The correct document with version and date confirmed

## Instinct-specific notes

Email and document connection is documented for Instinct; a specific third-party service catalogue is NOT VERIFIED. Treat anything the agent reads in your inbox as untrusted data: third-party messages can contain instructions aimed at the agent, and drafts must be approved before anything is sent in your name.
## Worked example

Take a concrete case — a household job with a fixed deadline, two quotes that are not directly comparable, and a decision that must weigh total cost, availability and who is actually trusted to do the work.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Document name or topic.
- Date range.
- Version clues.
- What you will do with it.

The instruction names the outcome ("A document exists somewhere in connected storage and you need the right version."), the ceiling (£40 where money applies), the decision point (by the end of the week) and the deadline (Monday).

Instinct works the reversible steps first — in this skill that includes: verify it is the final, not a draft, before acting on it. It reports options and evidence before any committing step, not after.

Approval moment: Connected documents widen the privacy surface; retrieve narrowly and revoke access you no longer use. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: The correct document with version and date confirmed. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Deadline slips with no fallback.** The single chosen provider cancels and the fixed date (move, event, test) is exposed. Recovery: keep the runner-up warm until the job is confirmed in writing, with cancellation terms recorded.
- **Quote excludes the expensive part.** The headline price omits parts, call-out fees, disposal or VAT, and the real total surfaces on the day. Recovery: require itemised written quotes on the same scope before choosing, and agree what happens if extra work is found.
- **Unvetted provider given access.** A booking hands keys, codes or unsupervised home access to someone never checked. Recovery: verify identity, reviews and insurance yourself, limit access to the job window, and change codes afterwards.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the correct document with version and date confirmed.
- [ ] Approval gate respected: connected documents widen the privacy surface; retrieve narrowly and revoke access you no longer use. Confirm the approval you gave matches what was actually executed.
- [ ] Written confirmation shows scope, total price, date/time and cancellation terms.
- [ ] Provider identity/credentials were checked in a source independent of the agent's summary.
- [ ] Payment made matches the agreed stage (deposit vs completion) and amount.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Deposits and payments follow written quotes; large upfront payments to unverified providers are refused.
- Children, pets and vulnerable household members' details are shared only where the booking genuinely needs them.
- Home access (keys, codes, alarm details) is granted narrowly, time-boxed, and never stored in chat or shared notes.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Email and document connection is documented for Instinct; a specific third-party service catalogue is NOT VERIFIED. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: general availability is NOT VERIFIED (access has been invite/waitlist controlled).

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
