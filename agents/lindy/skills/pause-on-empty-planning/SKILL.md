# Lindy — Pause-on-empty planning

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Actions pause when the pool empties; plan what that breaks. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Workflow criticality list
- manual fallbacks
- alert thresholds

## Workflow

1. Rank workflows by harm if paused
2. Write manual fallback for the top three
3. Alert early enough to act
4. Test the fallback once before you need it

## Guardrail

A paused invoice chase is an annoyance; a paused customer reply is a reputation event.

## Evidence of done

Pause plan with fallbacks and owners. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Pause behaviour is documented; which of your workflows pause first is your design choice.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
