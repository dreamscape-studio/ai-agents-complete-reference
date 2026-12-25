# Lindy — SSO/SCIM rollout planning

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Enterprise identity controls need sequencing, not a toggle flip. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- IdP
- user groups
- deprovisioning expectations

## Workflow

1. Confirm SSO/SCIM availability on your plan — documented for Enterprise
2. Pilot with one group before workspace-wide enforcement
3. Test deprovisioning with a dummy account
4. Document break-glass admin access

## Guardrail

Enforcing SSO before testing locks people out at scale.

## Evidence of done

Rollout plan with pilot results. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

SCIM deprovisioning that lags leaves seats and access behind departures.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
