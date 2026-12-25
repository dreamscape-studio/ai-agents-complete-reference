# Lindy — Drive file retrieval

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

The right Drive file exists but nobody can find it. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Drive scope
- naming conventions
- sharing rules

## Workflow

1. Search by content and owner, not filename alone
2. Return links with last-modified dates
3. Flag near-duplicate versions
4. Never change sharing settings during retrieval

## Guardrail

Retrieval must not widen access; sharing changes need owner approval.

## Evidence of done

File links with version notes. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

The newest file is not always the approved one; check ownership and comments.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
