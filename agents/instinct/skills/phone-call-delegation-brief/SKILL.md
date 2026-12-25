---
name: phone-call-delegation-brief
description: "Instinct skill: Phone-call delegation brief. Instinct is phone-first and, per the vendor, can use a phone much as you would; a call needs a tight brief."
---

# Instinct skill: Phone-call delegation brief

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Instinct is phone-first and, per the vendor, can use a phone much as you would; a call needs a tight brief.

## Inputs to gather first

- Who is being called and why
- Facts the caller may state
- What must not be agreed
- Callback number

## Workflow

1. Write the call goal, the facts that may be shared, and the commitments that require your approval
2. Agree what happens if the business asks for payment or personal data
3. Require a call summary with names, times, and any reference numbers
4. Verify important outcomes with the business directly

## Approval gate

Vendor capability claims are not independent proof; test phone delegation on a low-stakes call first.

## Evidence of done

Call summary with outcome, names, and references you can verify

## Instinct-specific notes

Instinct is text and phone first: text messaging, phone calls, Signal, Telegram, RCS, iOS and Android apps, and a web workspace at app.instinct.com are documented. WhatsApp availability became geographically restricted in December 2026 and the exact current country list is NOT VERIFIED, so confirm your channel works before depending on it for anything time-critical and keep a fallback channel.
## Worked example

Concrete case: a household job with a fixed deadline, two quotes that are not directly comparable, and a decision that must weigh total cost, availability and who is actually trusted to do the work.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Who is being called and why.
- Facts the caller may state.
- What must not be agreed.
- Callback number.

The instruction names the outcome ("Instinct is phone-first and, per the vendor, can use a phone much as you would; a call needs a tight brief."), the ceiling (£75 where money applies), the decision point (within 48 hours) and the deadline (Friday).

Instinct works the reversible steps first — in this skill that includes: require a call summary with names, times, and any reference numbers. It reports options and evidence before any committing step, not after.

Approval moment: Vendor capability claims are not independent proof; test phone delegation on a low-stakes call first. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Call summary with outcome, names, and references you can verify. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Quote excludes the expensive part.** The headline price omits parts, call-out fees, disposal or VAT, and the real total surfaces on the day. Recovery: require itemised written quotes on the same scope before choosing, and agree what happens if extra work is found.
- **Unvetted provider given access.** A booking hands keys, codes or unsupervised home access to someone never checked. Recovery: verify identity, reviews and insurance yourself, limit access to the job window, and change codes afterwards.
- **Deadline slips with no fallback.** The single chosen provider cancels and the fixed date (move, event, test) is exposed. Recovery: keep the runner-up warm until the job is confirmed in writing, with cancellation terms recorded.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: call summary with outcome, names, and references you can verify.
- [ ] Approval gate respected: vendor capability claims are not independent proof; test phone delegation on a low-stakes call first. Confirm the approval you gave matches what was actually executed.
- [ ] Payment made matches the agreed stage (deposit vs completion) and amount.
- [ ] Written confirmation shows scope, total price, date/time and cancellation terms.
- [ ] Provider identity/credentials were checked in a source independent of the agent's summary.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Children, pets and vulnerable household members' details are shared only where the booking genuinely needs them.
- Home access (keys, codes, alarm details) is granted narrowly, time-boxed, and never stored in chat or shared notes.
- Deposits and payments follow written quotes; large upfront payments to unverified providers are refused.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Instinct is text and phone first: text messaging, phone calls, Signal, Telegram, RCS, iOS and Android apps, and a web workspace at app.instinct.com are documented. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: exact current official wording on model-training use/opt-out was NOT VERIFIED in the pages checked.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
