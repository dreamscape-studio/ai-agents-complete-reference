# Lindy — Outlook triage rules

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Outlook in a Microsoft shop has its own folder politics. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Folders/categories
- shared mailboxes
- retention policy

## Workflow

1. Map existing folders before adding automation
2. Respect shared-mailbox ownership — drafts only
3. Align archive rules with retention policy
4. Test on one mailbox before team rollout

## Guardrail

Shared mailbox sends speak for the team; approval gate always.

## Evidence of done

Mailbox rule map and test results. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Retention policy violations are compliance events, not tidiness issues.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
