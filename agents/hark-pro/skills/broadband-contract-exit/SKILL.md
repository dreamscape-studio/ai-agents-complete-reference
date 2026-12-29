---
name: hark-pro-broadband-contract-exit
description: "Broadband contract exit with Hark Pro: planning a broadband exit around contract end and equipment return."
---

# Broadband contract exit — Hark Pro skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when planning a broadband exit around contract end and equipment return. It is grounded in Hark Pro's documented surfaces: Handoff cloud browser, Projects, Panels, Action Buttons, persistent memory, the encrypted vault, Slack and iMessage/RCS surfaces, and approval checks. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for planning a broadband exit around contract end and equipment return in one sentence, with deadline and timezone
- Source records or links Hark Pro should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the exit timeline with return receipts will be filed outside Hark Pro

## Steps

1. Prepare the inputs below and state the goal for planning a broadband exit around contract end and equipment return in one sentence with its deadline and ceiling.
2. Let Hark Pro do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the exit timeline with return receipts in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before paying an early termination fee unknowingly. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the exit timeline with return receipts exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.
- Whether Hark Pro supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is paying an early termination fee unknowingly; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Concrete case: a recurring charge that has crept up twice this year, a hard monthly ceiling it now threatens, and a decision needed before the next renewal date rather than after it.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal for planning a broadband exit around contract end and equipment return in one sentence, with deadline and timezone.
- Source records or links Hark Pro should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the exit timeline with return receipts will be filed outside Hark Pro.

The instruction names the outcome ("Use this when planning a broadband exit around contract end and equipment return."), the ceiling (£75 where money applies), the decision point (inside ten days) and the deadline (Friday).

Hark Pro works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before paying an early termination fee unknowingly. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the exit timeline with return receipts exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Renewal or price rise sails through unnoticed.** The watch task reported nothing because it checked the wrong date or the notice landed in spam. Recovery: anchor the watch to the contract's actual renewal date, confirm the notice channel, and decide cancel/renegotiate before the free-exit window closes.
- **Paying the wrong amount or the wrong account.** A transposed digit or a look-alike payee sends money somewhere unrecoverable. Recovery: stop further payments, contact the bank/merchant the same day with timestamps and amounts, and require payee-plus-amount read-back on every future approval card.
- **Duplicate payment after a retry.** The first attempt actually succeeded but reported failure, and the retry pays twice. Recovery: check the bank/merchant ledger before any retry, dispute the duplicate with both references, and make 'verify before retry' a standing rule.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the exit timeline with return receipts exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before paying an early termination fee unknowingly. Confirm the approval you gave matches what was actually executed.
- [ ] Receipts and references are filed outside the agent so the record survives losing access.
- [ ] The charge on the bank/card statement matches the approved payee and total to the cent.
- [ ] Any subscription changed shows its new price, renewal date and exit terms in the provider's own account page.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- A monthly ceiling covers plan fees, credits/top-ups and purchases together; one skill's spend is not invisible to the others.
- Every payment shows exact payee, full total including fees/tax, date and cancellation terms on the approval step — never a rounded or partial figure.
- Full card numbers, one-time codes and recovery keys never enter the conversation; payment happens through the documented vault/card/Link path only.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

No single documented capability in [capabilities](../../capabilities.md) maps cleanly onto this exact skill, so treat the fit as NOT VERIFIED: confirm the surface exists on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: usage limits are described only as multiples, not concrete quotas, so exact headroom for a long run is NOT VERIFIED.

Skill-specific limit already recorded above: Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.

## Related

- [All Hark Pro skills](../README.md)
- [Hark Pro overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
