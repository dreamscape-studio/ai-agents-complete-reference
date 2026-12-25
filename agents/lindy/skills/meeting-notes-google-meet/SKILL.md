# Lindy — Meeting notes for Google Meet

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Google Meet calls with external guests need clean follow-up. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Calendar scope
- guest domains
- redaction rules for external sharing

## Workflow

1. Identify external attendees from the invite
2. Produce an internal full version and an external-safe summary
3. Flag anything pricing- or roadmap-sensitive for removal
4. Send the external version only after approval

## Guardrail

Internal candour must not leak into the external summary by copy-paste.

## Evidence of done

Both versions stored, with the sent version identified. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Two versions drift; generate the external one from the internal one in the same run.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
