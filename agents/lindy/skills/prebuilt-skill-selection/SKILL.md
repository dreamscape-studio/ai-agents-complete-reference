---
name: prebuilt-skill-selection
description: "Prebuilt Skill Selection skill."
---

# Lindy — Prebuilt skill selection

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

40+ prebuilt skills are documented; picking the right one matters. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Task description
- data sensitivity
- channel

## Workflow

1. Match the task to the narrowest prebuilt skill
2. Check what it connects to before enabling
3. Run it report-only first
4. Record why it was chosen over a custom skill

## Guardrail

Prebuilt does not mean pre-approved for your data; review its access.

## Evidence of done

Selection note with access granted and first-run result. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Enabling several overlapping skills creates duplicate sends; one owner per workflow.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Concrete case: a first working version needed for real users to try, with three must-have flows, a hard list of non-goals, and a review point before anything is published or connected to live data.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Task description.
- Data sensitivity.
- Channel.

The ask, stated plainly: "40+ prebuilt skills are documented; picking the right one matters." — with a ceiling of £180 where money is involved, a decision needed inside ten days, and Tuesday as the hard deadline.

Lindy works the reversible steps first — in this skill that includes: run it report-only first. It reports options and evidence before any committing step, not after.

Approval moment: Prebuilt does not mean pre-approved for your data; review its access. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Selection note with access granted and first-run result. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Enabling several overlapping skills creates duplicate sends; one owner per workflow. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Over-broad permissions wired in early.** A connector, API key or desktop permission grants far more than the task needs. Recovery: revoke and re-issue with least privilege, audit what was touched, and keep the narrow scope as the standing rule.
- **Unreviewed code or content published.** The artefact ships with the agent's summary as the only review. Recovery: pull it back behind the gate, review the artefact itself (diff, build, pages), and publish only after the checklist passes.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: selection note with access granted and first-run result.
- [ ] Approval gate respected: prebuilt does not mean pre-approved for your data; review its access. Confirm the approval you gave matches what was actually executed.
- [ ] The built artefact itself was opened/run and the must-have flows exercised, not just described.
- [ ] Permissions granted match the least-privilege list agreed in the brief.
- [ ] Known defects and untested areas are listed explicitly beside the deliverable.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Generated code and assets are checked for licence and provenance before commercial use; unknown-origin material stays out.
- Nothing is deployed, published or connected to production accounts without explicit approval naming the target.
- Secrets and API keys live in the documented vault/secret store, never in prompts, code or chat.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "40+ prebuilt skills plus custom skills; model selection per task". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: official pricing pages conflicted on entry price/credits on the check date, so exact credit cost is NOT VERIFIED until checked in workspace Billing.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
