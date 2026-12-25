# Lindy — Shared-channel approval gates

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Lindy will write to CRM/email from a thread several people can trigger. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- List of write actions
- approver per action
- expiry for pending approvals

## Workflow

1. Enumerate every external write the skill can trigger
2. Route each write to a named approver in-thread
3. Expire stale approvals instead of executing them late
4. Log who approved what and when

## Guardrail

A reaction or silence is not approval; require an explicit yes from the named approver.

## Evidence of done

Approval log with action, approver, timestamp, and resulting record link. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Guardrails are configuration, not default behaviour — test with a harmless write first.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
