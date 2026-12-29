---
name: lindy-churn-risk-briefing
description: "Churn risk briefing with Lindy: briefing on churn-risk accounts from CRM and support signals."
---

# Churn risk briefing — Lindy skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Lindy or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when briefing on churn-risk accounts from CRM and support signals. It is grounded in Lindy's documented surfaces: Slack/Teams teammate work, connected inbox, calendar, CRM and documents, meeting notes, phone calls, routines, approval guardrails, per-active-user seats and the shared expiring credit pool. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for briefing on churn-risk accounts from CRM and support signals in one sentence, with deadline and timezone
- Source records or links Lindy should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the churn brief with evidence will be filed outside Lindy

## Steps

1. Prepare the inputs below and state the goal for briefing on churn-risk accounts from CRM and support signals in one sentence with its deadline and ceiling.
2. Let Lindy do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the churn brief with evidence in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before offering discounts unapproved. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the churn brief with evidence exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Lindy's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Official pricing pages conflicted on the check date, so entry price and credits must be verified in workspace Billing or checkout; HIPAA use requires Enterprise with a signed BAA.
- Whether Lindy supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is offering discounts unapproved; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Concrete case: a recurring stakeholder meeting whose notes must become owned actions within a day, with two decisions that were contested in the room and must be recorded as contested, not smoothed over.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- The goal for briefing on churn-risk accounts from CRM and support signals in one sentence, with deadline and timezone.
- Source records or links Lindy should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the churn brief with evidence will be filed outside Lindy.

You state the outcome in one sentence — "Use this when briefing on churn-risk accounts from CRM and support signals." — plus the bounds: $90 ceiling where spend applies, decision by the end of the week, nothing committed after Saturday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before offering discounts unapproved. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the churn brief with evidence exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Lindy's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Notes invent a decision that was never made.** The summary upgrades a discussion into an agreement. Recovery: mark every decision with who said it, downgrade unconfirmed items to 'proposed', and get the owner to confirm before actions are assigned.
- **Action items without owners or dates.** Tasks float unowned and quietly expire. Recovery: refuse to close the notes until each action has one named owner and a date, or is explicitly parked.
- **Sensitive content leaks into the shared summary.** Personnel, pricing or legal discussion is pasted into a broadly visible doc. Recovery: split the record into shared notes and a restricted annex, and check the sharing list before sending.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the churn brief with evidence exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Lindy's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before offering discounts unapproved. Confirm the approval you gave matches what was actually executed.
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

No single documented capability in [capabilities](../../capabilities.md) maps cleanly onto this exact skill, so treat the fit as NOT VERIFIED: confirm the surface exists on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: official pricing pages conflicted on entry price/credits on the check date, so exact credit cost is NOT VERIFIED until checked in workspace Billing.

Skill-specific limit already recorded above: Official pricing pages conflicted on the check date, so entry price and credits must be verified in workspace Billing or checkout; HIPAA use requires Enterprise with a signed BAA.

## Related

- [All Lindy skills](../README.md)
- [Lindy overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
