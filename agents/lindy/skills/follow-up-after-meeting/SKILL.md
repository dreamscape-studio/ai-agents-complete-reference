---
name: follow-up-after-meeting
description: "Follow Up After Meeting skill."
---

# Lindy — Follow-up after a meeting

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Actions agreed in a call need chasing without nagging. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Action list with owners/dates
- chase cadence
- escalation contact

## Workflow

1. Send each owner their own actions only
2. Remind once before the deadline and once after
3. Escalate to the meeting owner, not the whole group
4. Close actions only on evidence, not on 'done' claims

## Guardrail

Chasing cadence stops the moment someone replies with a blocker.

## Evidence of done

Per-action status table with evidence links. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Public shaming in a shared channel kills adoption; chase privately first.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Take a concrete case — a recurring stakeholder meeting whose notes must become owned actions within a day, with two decisions that were contested in the room and must be recorded as contested, not smoothed over.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Action list with owners/dates.
- Chase cadence.
- Escalation contact.

You state the outcome in one sentence — "Actions agreed in a call need chasing without nagging." — plus the bounds: $90 ceiling where spend applies, decision before the end of the month, nothing committed after Saturday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: escalate to the meeting owner, not the whole group. It reports options and evidence before any committing step, not after.

Approval moment: Chasing cadence stops the moment someone replies with a blocker. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Per-action status table with evidence links. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Public shaming in a shared channel kills adoption; chase privately first. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Action items without owners or dates.** Tasks float unowned and quietly expire. Recovery: refuse to close the notes until each action has one named owner and a date, or is explicitly parked.
- **Sensitive content leaks into the shared summary.** Personnel, pricing or legal discussion is pasted into a broadly visible doc. Recovery: split the record into shared notes and a restricted annex, and check the sharing list before sending.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: per-action status table with evidence links.
- [ ] Approval gate respected: chasing cadence stops the moment someone replies with a blocker. Confirm the approval you gave matches what was actually executed.
- [ ] Decisions match what participants confirm, with disagreements recorded as such.
- [ ] The document's sharing settings match the approved audience.
- [ ] Every action in the follow-up has an owner, a date and a source line in the notes.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Recording/transcription happens only where participants have consented and the platform rules allow it.
- Notes distinguish verbatim decisions, paraphrase and agent inference; inference is labelled, never presented as minutes.
- Distribution lists are approved per document; a wider audience than the meeting itself needs its own yes.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Meeting joining/recording/notes for Zoom, Google Meet and Microsoft Teams, with follow-up sending". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: official pricing pages conflicted on entry price/credits on the check date, so exact credit cost is NOT VERIFIED until checked in workspace Billing.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
