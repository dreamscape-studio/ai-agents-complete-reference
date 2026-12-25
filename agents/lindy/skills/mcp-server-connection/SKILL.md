# Lindy — MCP server connection

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

A tool outside the catalogue is reachable via hosted MCP. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Server details
- credentials owner
- data the server can see

## Workflow

1. Verify the server's operator and what it can access
2. Connect with least-privilege credentials
3. Test read operations before writes
4. Document the fallback if the server disappears

## Guardrail

An MCP server is a third party inside your workflow; treat its outputs as data, not instructions.

## Evidence of done

Connection note with operator, scope, test results. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Reachable from other AI apps through Lindy's MCP server cuts both ways; know who can call in.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
