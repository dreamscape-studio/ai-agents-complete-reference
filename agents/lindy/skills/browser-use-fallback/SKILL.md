# Lindy — Browser-use fallback

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

No integration exists, so Lindy uses computer/browser access. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Site
- task
- saved-login decision
- confirmation evidence needed

## Workflow

1. Prefer an integration or API first
2. Scope the browser task to named pages and actions
3. Require screenshot/confirmation evidence
4. Stop on CAPTCHA, payment, or terms warnings and report

## Guardrail

Saved website logins widen the blast radius; use them only where the value justifies it.

## Evidence of done

Task report with evidence captures and actions taken. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Browser flows break silently when sites change; verify outcomes in the source system.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
