---
name: custom-skill-authoring
description: "Custom Skill Authoring skill."
---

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
## Worked example

Take a concrete case — a first working version needed for real users to try, with three must-have flows, a hard list of non-goals, and a review point before anything is published or connected to live data.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Workflow steps.
- Inputs.
- Approval points.
- Failure modes.

The ask, stated plainly: "A repeated workflow deserves a named, bounded skill." — with a ceiling of £180 where money is involved, a decision needed within 48 hours, and Saturday as the hard deadline.

Lindy works the reversible steps first — in this skill that includes: test on three real cases, one of them adversarial. It reports options and evidence before any committing step, not after.

Approval moment: A skill that can spend or send needs its approval gate inside the skill text. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Skill text, test cases, and results. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Skills copied from another tool carry that tool's assumptions; rewrite for Lindy's channels. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **It demos well and breaks on real data.** Happy-path testing hides empty states, permissions and error handling. Recovery: run the acceptance test with realistic and hostile inputs, fix the failing flows, and re-test before any launch step.
- **Over-broad permissions wired in early.** A connector, API key or desktop permission grants far more than the task needs. Recovery: revoke and re-issue with least privilege, audit what was touched, and keep the narrow scope as the standing rule.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: skill text, test cases, and results.
- [ ] Approval gate respected: A skill that can spend or send needs its approval gate inside the skill text. Confirm the approval you gave matches what was actually executed.
- [ ] Permissions granted match the least-privilege list agreed in the brief.
- [ ] Known defects and untested areas are listed explicitly beside the deliverable.
- [ ] The built artefact itself was opened/run and the must-have flows exercised, not just described.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Nothing is deployed, published or connected to production accounts without explicit approval naming the target.
- Secrets and API keys live in the documented vault/secret store, never in prompts, code or chat.
- Generated code and assets are checked for licence and provenance before commercial use; unknown-origin material stays out.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "40+ prebuilt skills plus custom skills; model selection per task". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
