---
name: browser-use-fallback
description: "Browser Use Fallback skill."
---

# Lindy — Browser-use fallback

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

No integration exists, so Lindy uses computer/browser access. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Site
- task
- saved-login decision
- confirmation evidence needed

## Workflow

1. Prefer an integration or API first
2. Scope the browser task to named pages and actions
3. Require screenshot/confirmation evidence
4. Stop on CAPTCHA, payment, or terms warnings and report

## Guardrail

Saved website logins widen the blast radius; use them only where the value justifies it.

## Evidence of done

Task report with evidence captures and actions taken. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Browser flows break silently when sites change; verify outcomes in the source system.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Concrete case: a first working version needed for real users to try, with three must-have flows, a hard list of non-goals, and a review point before anything is published or connected to live data.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Site.
- Task.
- Saved-login decision.
- Confirmation evidence needed.

You state the outcome in one sentence — "No integration exists, so Lindy uses computer/browser access." — plus the bounds: $60 ceiling where spend applies, decision before the end of the month, nothing committed after Saturday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: require screenshot/confirmation evidence. It reports options and evidence before any committing step, not after.

Approval moment: Saved website logins widen the blast radius; use them only where the value justifies it. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Task report with evidence captures and actions taken. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Browser flows break silently when sites change; verify outcomes in the source system. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **It demos well and breaks on real data.** Happy-path testing hides empty states, permissions and error handling. Recovery: run the acceptance test with realistic and hostile inputs, fix the failing flows, and re-test before any launch step.
- **Over-broad permissions wired in early.** A connector, API key or desktop permission grants far more than the task needs. Recovery: revoke and re-issue with least privilege, audit what was touched, and keep the narrow scope as the standing rule.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: task report with evidence captures and actions taken.
- [ ] Approval gate respected: saved website logins widen the blast radius; use them only where the value justifies it. Confirm the approval you gave matches what was actually executed.
- [ ] Known defects and untested areas are listed explicitly beside the deliverable.
- [ ] The built artefact itself was opened/run and the must-have flows exercised, not just described.
- [ ] Permissions granted match the least-privilege list agreed in the brief.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Generated code and assets are checked for licence and provenance before commercial use; unknown-origin material stays out.
- Nothing is deployed, published or connected to production accounts without explicit approval naming the target.
- Secrets and API keys live in the documented vault/secret store, never in prompts, code or chat.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Computer/browser use for tools without an integration". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
