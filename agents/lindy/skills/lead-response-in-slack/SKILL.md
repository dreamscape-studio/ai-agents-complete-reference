# Lindy — Lead response in Slack

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

A new lead lands in CRM/inbox and speed of first reply matters. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Lead source
- qualification questions
- booking link rules
- disqualifiers

## Workflow

1. Detect the new lead and pull its source context
2. Draft a first reply using only verified product facts
3. Ask the qualification questions in one message
4. Offer meeting times only after qualification passes

## Guardrail

Do not quote price, discounts, or delivery dates unless they are in an approved source you supplied.

## Evidence of done

Sent message copy, lead record link, and time from arrival to first reply. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Fast wrong replies damage trust more than slower correct ones; keep claims sourced.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
