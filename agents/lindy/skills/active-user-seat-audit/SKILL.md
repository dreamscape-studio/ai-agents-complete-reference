# Lindy — Active-user seat audit

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Anyone using Lindy in Slack takes a paid seat. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Workspace member list
- who actually used Lindy this month

## Workflow

1. List active users from Billing/admin
2. Match against people who still need access
3. Remove or restrict dormant users per admin controls
4. Re-audit after every team change

## Guardrail

Seat cost grows per active user; casual channel exposure is a billing decision.

## Evidence of done

Seat list with keep/remove decisions and dates. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

A viral internal demo can create seats faster than value; stage the rollout.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
