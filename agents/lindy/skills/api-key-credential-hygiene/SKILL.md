# Lindy — API-key credential hygiene

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

API-key credentials connect tools the catalogue misses. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Key owner
- scope
- rotation date
- where the key is stored

## Workflow

1. Create a dedicated key per integration, never a personal master key
2. Scope it to the minimum operations
3. Record creation and rotation dates
4. Revoke on staff departure or suspicion

## Guardrail

Keys never go in Slack threads, prompts, or shared docs.

## Evidence of done

Credential register without the secret values themselves. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

A key pasted into a thread is a key published to the channel.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
