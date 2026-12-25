# Lindy — HubSpot pipeline hygiene

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

CRM stages rot because updates depend on memory. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Pipeline stages
- required fields
- stale threshold

## Workflow

1. Flag deals with no activity past the threshold
2. Propose stage changes with evidence from email/meetings
3. Require human approval for stage moves past qualification
4. Report hygiene weekly to the pipeline owner

## Guardrail

Hygiene nudges must not become fabricated activity.

## Evidence of done

Hygiene report with proposed vs approved changes. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Auto-advancing stages inflates forecasts; evidence first.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
