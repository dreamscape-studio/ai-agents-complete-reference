# Lindy — Rescheduling without double-booking

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

A meeting must move and three calendars are involved. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Original invite
- constraints
- who must attend vs optional

## Workflow

1. Find slots that keep required attendees
2. Check buffers before and after each option
3. Propose two options with reasons
4. Move the invite and notify with what changed

## Guardrail

Do not cancel the original until the new time is accepted.

## Evidence of done

Old and new times, acceptance evidence, updated invite link. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Optional attendees silently dropped become blockers later; list who was dropped.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
