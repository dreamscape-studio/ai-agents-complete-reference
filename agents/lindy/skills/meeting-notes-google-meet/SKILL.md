---
name: meeting-notes-google-meet
description: "Meeting Notes Google Meet skill."
---

# Lindy — Meeting notes for Google Meet

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Google Meet calls with external guests need clean follow-up. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Calendar scope
- guest domains
- redaction rules for external sharing

## Workflow

1. Identify external attendees from the invite
2. Produce an internal full version and an external-safe summary
3. Flag anything pricing- or roadmap-sensitive for removal
4. Send the external version only after approval

## Guardrail

Internal candour must not leak into the external summary by copy-paste.

## Evidence of done

Both versions stored, with the sent version identified. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Two versions drift; generate the external one from the internal one in the same run.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Take a concrete case — a recurring stakeholder meeting whose notes must become owned actions within a day, with two decisions that were contested in the room and must be recorded as contested, not smoothed over.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Calendar scope.
- Guest domains.
- Redaction rules for external sharing.

The instruction names the outcome ("Google Meet calls with external guests need clean follow-up."), the ceiling (£40 where money applies), the decision point (inside ten days) and the deadline (Thursday).

Lindy works the reversible steps first — in this skill that includes: flag anything pricing- or roadmap-sensitive for removal. It reports options and evidence before any committing step, not after.

Approval moment: Internal candour must not leak into the external summary by copy-paste. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Both versions stored, with the sent version identified. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Two versions drift; generate the external one from the internal one in the same run. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Sensitive content leaks into the shared summary.** Personnel, pricing or legal discussion is pasted into a broadly visible doc. Recovery: split the record into shared notes and a restricted annex, and check the sharing list before sending.
- **Notes invent a decision that was never made.** The summary upgrades a discussion into an agreement. Recovery: mark every decision with who said it, downgrade unconfirmed items to 'proposed', and get the owner to confirm before actions are assigned.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: both versions stored, with the sent version identified.
- [ ] Approval gate respected: internal candour must not leak into the external summary by copy-paste. Confirm the approval you gave matches what was actually executed.
- [ ] Decisions match what participants confirm, with disagreements recorded as such.
- [ ] The document's sharing settings match the approved audience.
- [ ] Every action in the follow-up has an owner, a date and a source line in the notes.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Distribution lists are approved per document; a wider audience than the meeting itself needs its own yes.
- Recording/transcription happens only where participants have consented and the platform rules allow it.
- Notes distinguish verbatim decisions, paraphrase and agent inference; inference is labelled, never presented as minutes.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Meeting joining/recording/notes for Zoom, Google Meet and Microsoft Teams, with follow-up sending". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
