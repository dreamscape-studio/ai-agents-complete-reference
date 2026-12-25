---
name: calendar-scheduling-negotiation
description: "Calendar Scheduling Negotiation skill."
---

# Lindy — Calendar scheduling negotiation

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Scheduling across time zones eats an afternoon of email. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Calendar access
- working hours
- buffer rules
- preferred meeting lengths

## Workflow

1. Propose times inside everyone's stated hours
2. Hold no tentative blocks without telling the owner
3. Confirm timezone explicitly in every proposal
4. Book only after a human accepts a slot

## Guardrail

Never double-book over a focus block marked protected.

## Evidence of done

Calendar invite with timezone, attendees, and agenda line. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

'Next Tuesday' ambiguity: always restate the full date.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Take a concrete case — a week where two fixed commitments collide, one movable meeting has three possible slots, and a protected block (family time, focus time, quiet hours) must not be traded away silently.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Calendar access.
- Working hours.
- Buffer rules.
- Preferred meeting lengths.

You state the outcome in one sentence — "Scheduling across time zones eats an afternoon of email." — plus the bounds: £75 ceiling where spend applies, decision by the end of the week, nothing committed after Monday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: confirm timezone explicitly in every proposal. It reports options and evidence before any committing step, not after.

Approval moment: Never double-book over a focus block marked protected. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Calendar invite with timezone, attendees, and agenda line. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** 'Next Tuesday' ambiguity: always restate the full date. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Double-booking created while fixing a conflict.** The moved event lands on top of a third commitment the agent did not check. Recovery: re-read the full calendar after every change, undo the clashing move, and require a conflict check across all connected calendars before confirming.
- **Timezone conversion error.** An invite created in one zone displays an hour off for a participant elsewhere. Recovery: restate the event in each participant's local time in the confirmation, and fix the stored zone rather than adding a compensating hour.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: calendar invite with timezone, attendees, and agenda line.
- [ ] Approval gate respected: never double-book over a focus block marked protected. Confirm the approval you gave matches what was actually executed.
- [ ] The calendar itself (not the summary) shows the final times, zones and attendees for every changed event.
- [ ] No overlaps remain across connected calendars in the affected window.
- [ ] Everyone affected received the update through the calendar, not only a chat message.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Quiet-hours and escalation rules are explicit: what may interrupt, through which channel, and what waits until morning.
- No event is moved, declined or cancelled in someone else's name without approval naming the event and the affected people.
- Calendar details (titles, locations, attendees) are shared only with the people already on the invite.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Inbox triage, reply drafting, scheduling, rescheduling and follow-ups". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: official pricing pages conflicted on entry price/credits on the check date, so exact credit cost is NOT VERIFIED until checked in workspace Billing.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
