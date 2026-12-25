---
name: google-calendar-conflict-check
description: "Google Calendar Conflict Check skill."
---

# Lindy — Google Calendar conflict check

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Double-bookings slip in through multiple calendars. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Calendars in scope
- travel/buffer rules
- protected blocks

## Workflow

1. Check all in-scope calendars before proposing times
2. Include buffers and travel where relevant
3. Flag conflicts with evidence, not just 'busy'
4. Re-check at booking time, not only proposal time

## Guardrail

Private calendar details stay private; report busy/free, not titles, to others.

## Evidence of done

Conflict report with slots verified. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

A slot free at proposal time may be taken by acceptance time.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Concrete case: a week where two fixed commitments collide, one movable meeting has three possible slots, and a protected block (family time, focus time, quiet hours) must not be traded away silently.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Calendars in scope.
- Travel/buffer rules.
- Protected blocks.

The instruction names the outcome ("Double-bookings slip in through multiple calendars."), the ceiling ($90 where money applies), the decision point (inside ten days) and the deadline (Saturday).

Lindy works the reversible steps first — in this skill that includes: flag conflicts with evidence, not just 'busy'. It reports options and evidence before any committing step, not after.

Approval moment: Private calendar details stay private; report busy/free, not titles, to others. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Conflict report with slots verified. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** A slot free at proposal time may be taken by acceptance time. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Timezone conversion error.** An invite created in one zone displays an hour off for a participant elsewhere. Recovery: restate the event in each participant's local time in the confirmation, and fix the stored zone rather than adding a compensating hour.
- **Silent erosion of protected time.** Small 'just this once' moves eat the quiet hours or focus block the rules were meant to defend. Recovery: restore the block, log the exception explicitly, and make the agent ask before touching protected time again.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: conflict report with slots verified.
- [ ] Approval gate respected: private calendar details stay private; report busy/free, not titles, to others. Confirm the approval you gave matches what was actually executed.
- [ ] No overlaps remain across connected calendars in the affected window.
- [ ] Everyone affected received the update through the calendar, not only a chat message.
- [ ] The calendar itself (not the summary) shows the final times, zones and attendees for every changed event.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- No event is moved, declined or cancelled in someone else's name without approval naming the event and the affected people.
- Calendar details (titles, locations, attendees) are shared only with the people already on the invite.
- Quiet-hours and escalation rules are explicit: what may interrupt, through which channel, and what waits until morning.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Meeting joining/recording/notes for Zoom, Google Meet and Microsoft Teams, with follow-up sending". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
