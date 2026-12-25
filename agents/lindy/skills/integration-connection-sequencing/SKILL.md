# Lindy — Integration connection sequencing

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Connecting everything at once makes failures undebuggable. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Tool list ranked by sensitivity
- owner per tool

## Workflow

1. Connect calendar before email, email before CRM, CRM before anything financial
2. Run one harmless task per integration
3. Record scope granted and revocation path
4. Widen scope only after a clean week

## Guardrail

Prefer official OAuth flows; never paste passwords or one-time codes into chat.

## Evidence of done

Connection register with scope, date, revocation path. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Broad scopes granted on day one are rarely revisited; start narrow.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
