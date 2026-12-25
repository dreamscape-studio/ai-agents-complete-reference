# Lindy — Phone booking calls

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Callers want to book, reschedule, or cancel by phone. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Calendar rules
- identity check
- confirmation method

## Workflow

1. Verify identity with the agreed check before changing a booking
2. Offer real slots from the calendar only
3. Confirm date, time, timezone aloud
4. Send written confirmation after the call

## Guardrail

No booking changes for a caller who fails the identity check; take a message instead.

## Evidence of done

Booking reference and confirmation sent. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Spoken times mishear easily; repeat back digits and dates.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
