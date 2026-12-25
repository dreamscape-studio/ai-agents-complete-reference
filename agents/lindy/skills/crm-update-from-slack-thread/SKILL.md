# Lindy — CRM update from a Slack thread

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

A deal decision happens in Slack and never reaches the CRM. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- CRM name (e.g. HubSpot)
- field map
- which thread markers count

## Workflow

1. Read the thread and extract stage, amount, next step, owner
2. Show the proposed field changes before writing
3. Write only fields that changed
4. Link the CRM record back into the thread

## Guardrail

Never overwrite a human-entered amount or close date without showing old vs new.

## Evidence of done

Before/after field list and the CRM record URL. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Slack banter contains hypotheticals; require a decision marker such as 'decided:'.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
