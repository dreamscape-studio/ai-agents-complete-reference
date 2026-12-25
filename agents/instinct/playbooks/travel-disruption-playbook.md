# Travel disruption playbook — Instinct playbook

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when handling a disrupted travel day from options to compensation. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for handling a disrupted travel day from options to compensation in one sentence, with deadline and timezone
- Source records or links Instinct should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the disruption record will be filed outside Instinct

## Steps

1. Confirm the trigger for handling a disrupted travel day from options to compensation has actually occurred and name the owner for this run.
2. Run the phases in order; each phase ends with a checkable artefact before the next begins.
3. Hold every committing step at the approval gate below, even under time pressure.
4. If a phase fails, switch to the named fallback instead of improvising a new route mid-incident.
5. Close with the disruption record: outcome, cost, and one rule or template improvement for the next run.

## Approval gate

Stop and get an explicit yes before rebooking without approval. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the disruption record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is rebooking without approval; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Instinct playbooks](README.md)
- [Instinct overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
