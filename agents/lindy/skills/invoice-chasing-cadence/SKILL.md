# Lindy — Invoice chasing cadence

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Overdue invoices need polite, escalating reminders. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Invoice list
- due dates
- tone ladder
- who can approve discounts/payment plans

## Workflow

1. Bucket invoices by days overdue
2. Draft the reminder matching the tone ladder step
3. Attach the invoice and payment details every time
4. Stop the cadence on payment, dispute, or reply

## Guardrail

Never offer a discount, waiver, or payment plan without finance approval.

## Evidence of done

Reminder copies, aging bucket movement, payments received. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Chasing a disputed invoice as if it were ignored destroys the relationship; check dispute flags first.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
