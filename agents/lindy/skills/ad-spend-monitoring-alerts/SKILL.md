# Lindy — Ad-spend monitoring alerts

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Ad spend drifts over budget between manual checks. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Accounts to read
- daily caps
- alert threshold
- who can pause campaigns

## Workflow

1. Read spend on a routine
2. Alert only past the threshold with amount and pace
3. Recommend, do not execute, budget changes
4. Summarise weekly with cost per result if data exists

## Guardrail

Pausing or raising budgets is a spend decision needing human approval.

## Evidence of done

Alert log with spend figures and the human decision taken. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Platform attribution lags; state the data timestamp in every alert.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
