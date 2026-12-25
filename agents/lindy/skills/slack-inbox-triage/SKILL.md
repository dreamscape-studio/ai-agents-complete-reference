# Lindy — Slack inbox triage

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

A shared Slack channel fills with requests nobody owns. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Channel name
- triage hours
- owner map by topic
- urgent keywords

## Workflow

1. Watch the named channel only
2. Classify each new request by topic and urgency
3. Assign a named human owner or draft the reply
4. Post one triage summary per interval, not a message per item

## Guardrail

Never answer a customer-facing question in a shared channel without an approval rule for that topic.

## Evidence of done

Triage summary linking each original thread, its owner, and its status. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Triage in a busy channel makes every participant an active user — count seats before inviting the whole workspace.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
