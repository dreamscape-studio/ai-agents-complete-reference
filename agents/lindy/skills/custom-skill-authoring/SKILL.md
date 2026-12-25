# Lindy — Custom skill authoring

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

A repeated workflow deserves a named, bounded skill. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Workflow steps
- inputs
- approval points
- failure modes

## Workflow

1. Write trigger, inputs, steps, guardrails, evidence
2. Include the refusal shape: what it declines and says
3. Test on three real cases, one of them adversarial
4. Version the skill when rules change

## Guardrail

A skill that can spend or send needs its approval gate inside the skill text.

## Evidence of done

Skill text, test cases, and results. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Skills copied from another tool carry that tool's assumptions; rewrite for Lindy's channels.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
