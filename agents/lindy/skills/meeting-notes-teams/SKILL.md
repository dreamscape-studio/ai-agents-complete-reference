# Lindy — Meeting notes for Microsoft Teams

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Teams meetings in a Microsoft shop need notes in the team channel. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Teams channel
- meeting series
- retention expectations

## Workflow

1. Join the scheduled Teams meeting
2. Post structured notes to the named channel
3. Tag action owners in the channel
4. Link the recording/transcript location if available

## Guardrail

Check whether channel membership includes guests before posting sensitive notes.

## Evidence of done

Channel post link and action-owner list. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Posting to a wide channel is publication; choose the narrowest channel that fits.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
