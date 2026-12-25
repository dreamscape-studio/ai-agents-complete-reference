# Lindy — Spreadsheet update from email

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Figures arrive by email and belong in a sheet. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Sheet (e.g. Google Sheets)
- column map
- sender allowlist

## Workflow

1. Parse only from allowlisted senders
2. Show proposed cell changes before writing
3. Keep a change log with source email link
4. Flag figures that move beyond a sanity threshold

## Guardrail

Never overwrite formulas with values; write to input cells only.

## Evidence of done

Change log with before/after and source. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

One misread decimal corrupts a quarter; sanity thresholds catch most.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
