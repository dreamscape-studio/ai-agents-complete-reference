# Training opt-out check — Instinct security-audit

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when checking model-training opt-out status from official wording. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for checking model-training opt-out status from official wording in one sentence, with deadline and timezone
- Source records or links Instinct should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the opt-out evidence record will be filed outside Instinct

## Steps

1. Scope the audit to checking model-training opt-out status from official wording only: list the accounts, scopes, people and data classes actually in reach.
2. Collect evidence from the source systems (settings pages, registers, logs), not from Instinct's summary of itself.
3. Test the risky path deliberately in a safe way, for example whether assuming opt-out without verification can happen without an approval prompt.
4. Record each finding as pass, fail or NOT VERIFIED with the evidence link or screenshot name beside it.
5. Fix or revoke first, re-test second, and file the opt-out evidence record with a review date; an audit without a re-test is only a list.

## Approval gate

Stop and get an explicit yes before assuming opt-out without verification. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the opt-out evidence record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is assuming opt-out without verification; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Instinct security-audits](README.md)
- [Instinct overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
