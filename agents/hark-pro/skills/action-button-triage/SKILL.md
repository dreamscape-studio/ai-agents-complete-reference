---
name: hark-pro-action-button-triage
description: Turn proactive Action Buttons into a short daily decision list instead of a stream of nudges.
---

# Action Button Triage (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Turn proactive Action Buttons into a short daily decision list instead of a stream of nudges.

## Hark surface
Suggested/prioritised Action Buttons. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Group suggestions by consequence: money, people, deadlines, curiosity
2. Expire stale suggestions explicitly rather than letting them accumulate
3. Record which suggestions were accepted so repeat low-value ones can be suppressed by instruction

## Approval gate
Accepting any suggestion that spends, sends or books. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
The triaged list with accept/defer/dismiss and a one-line reason each. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Mistaking a suggestion's confidence for evidence; require the source behind each button. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
