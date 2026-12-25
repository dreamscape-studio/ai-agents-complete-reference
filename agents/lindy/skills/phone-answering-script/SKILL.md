# Lindy — Phone answering script

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Calls to Lindy's own number need a bounded script. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Opening line
- what it may answer
- message-taking fields
- transfer rules

## Workflow

1. Greet and identify as an AI assistant where required
2. Answer only from the approved FAQ
3. Take name, number, reason, urgency for everything else
4. Summarise each call to the owner immediately

## Guardrail

State clearly what it cannot do; never improvise prices or availability on a call.

## Evidence of done

Call summary per call with caller details and outcome. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Phone credits run per minute (documented from 25 credits/minute plus number rental); long small talk is a cost.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
