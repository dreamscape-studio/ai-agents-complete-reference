---
name: bill-dispute-preparation
description: "Instinct skill: Bill dispute preparation. A bill looks wrong and you need the evidence assembled before arguing."
---

# Instinct skill: Bill dispute preparation

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A bill looks wrong and you need the evidence assembled before arguing.

## Inputs to gather first

- Provider
- Disputed amount
- Correct amount and why
- Meter readings or usage records
- Prior bills

## Workflow

1. Assemble the timeline: bills, readings, payments
2. Draft the dispute stating facts and the correction requested
3. Approve the draft before it is sent
4. Track the provider's reference number and response deadline

## Approval gate

Do not withhold payment on advice from an agent alone; ask the provider what must be paid while the dispute runs.

## Evidence of done

Dispute pack with evidence, approved message, and a tracked reference

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.
## Worked example

Concrete case: a recurring charge that has crept up twice this year, a hard monthly ceiling it now threatens, and a decision needed before the next renewal date rather than after it.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Provider.
- Disputed amount.
- Correct amount and why.
- Meter readings or usage records.
- Prior bills.

You state the outcome in one sentence — "A bill looks wrong and you need the evidence assembled before arguing." — plus the bounds: $150 ceiling where spend applies, decision before the end of the month, nothing committed after Monday without a fresh yes.

Instinct works the reversible steps first — in this skill that includes: approve the draft before it is sent. It reports options and evidence before any committing step, not after.

Approval moment: Do not withhold payment on advice from an agent alone; ask the provider what must be paid while the dispute runs. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Dispute pack with evidence, approved message, and a tracked reference. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Renewal or price rise sails through unnoticed.** The watch task reported nothing because it checked the wrong date or the notice landed in spam. Recovery: anchor the watch to the contract's actual renewal date, confirm the notice channel, and decide cancel/renegotiate before the free-exit window closes.
- **Paying the wrong amount or the wrong account.** A transposed digit or a look-alike payee sends money somewhere unrecoverable. Recovery: stop further payments, contact the bank/merchant the same day with timestamps and amounts, and require payee-plus-amount read-back on every future approval card.
- **Duplicate payment after a retry.** The first attempt actually succeeded but reported failure, and the retry pays twice. Recovery: check the bank/merchant ledger before any retry, dispute the duplicate with both references, and make 'verify before retry' a standing rule.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: dispute pack with evidence, approved message, and a tracked reference.
- [ ] Approval gate respected: do not withhold payment on advice from an agent alone; ask the provider what must be paid while the dispute runs. Confirm the approval you gave matches what was actually executed.
- [ ] The charge on the bank/card statement matches the approved payee and total to the cent.
- [ ] Any subscription changed shows its new price, renewal date and exit terms in the provider's own account page.
- [ ] Receipts and references are filed outside the agent so the record survives losing access.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Full card numbers, one-time codes and recovery keys never enter the conversation; payment happens through the documented vault/card/Link path only.
- A monthly ceiling covers plan fees, credits/top-ups and purchases together; one skill's spend is not invisible to the others.
- Every payment shows exact payee, full total including fees/tax, date and cancellation terms on the approval step — never a rounded or partial figure.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: general availability is NOT VERIFIED (access has been invite/waitlist controlled).

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
