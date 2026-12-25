---
name: hark-pro-form-filling-with-verification
description: Delegate long web forms to Handoff while keeping identity and declaration fields under human eyes.
---

# Form Filling With Verification (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Delegate long web forms to Handoff while keeping identity and declaration fields under human eyes.

## Hark surface
Handoff form completion. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Supply field values in a structured brief, marking which are exact and which Hark may infer
2. Require a pre-submit summary of every field as filled
3. Declarations, consent checkboxes and signatures are read back word for word

## Approval gate
Final submit, and any legal declaration or consent. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Pre-submit field summary and the confirmation page or reference number. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Autofill pulling a stale address from memory into a form that decides eligibility. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
