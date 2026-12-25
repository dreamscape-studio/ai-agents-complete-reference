# Lindy — Approval queue management

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Approvals pile up and stale ones execute late. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Approver list
- expiry window
- priority rules

## Workflow

1. One queue, oldest-first within priority
2. Each item shows action, cost, recipient, expiry
3. Expired items are re-drafted, never auto-sent
4. Daily digest of what is waiting and on whom

## Guardrail

Approval fatigue causes rubber-stamping; batch low-risk items, isolate high-risk ones.

## Evidence of done

Queue report with ages and decisions. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

An approval asked in a busy channel is an approval missed; route to the approver directly.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
