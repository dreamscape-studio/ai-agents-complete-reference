---
name: memory-correction
description: "Instinct skill: Memory correction. The agent remembers preferences and people; wrong memory produces confident errors."
---

# Instinct skill: Memory correction

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

The agent remembers preferences and people; wrong memory produces confident errors.

## Inputs to gather first

- What it remembers
- What is wrong or outdated
- What must be forgotten

## Workflow

1. Ask for a list of remembered preferences, people, and projects
2. Correct errors explicitly and confirm deletion of wrong items
3. Re-check after a week that corrections stuck
4. Keep sensitive facts out of memory entirely

## Approval gate

Secondary sources report model-training use unless you opt out, exact wording NOT VERIFIED; minimise what you teach it.

## Evidence of done

Corrected memory with deletions confirmed

## Instinct-specific notes

Connected-account and payment access creates substantial privacy and transaction risk. Secondary sources report model-training use unless you opt out; the exact current official wording was NOT VERIFIED in the pages checked. Connect one account at a time, narrowest scope first, and keep confirmations outside the agent.
## Worked example

Concrete case: a setup that has grown organically — several connected accounts, overlapping permissions, rules written at different times — and now needs one deliberate pass before more automation is layered on.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- What it remembers.
- What is wrong or outdated.
- What must be forgotten.

You state the outcome in one sentence — "The agent remembers preferences and people; wrong memory produces confident errors." — plus the bounds: £180 ceiling where spend applies, decision within 48 hours, nothing committed after Thursday without a fresh yes.

Instinct works the reversible steps first — in this skill that includes: re-check after a week that corrections stuck. It reports options and evidence before any committing step, not after.

Approval moment: Secondary sources report model-training use unless you opt out, exact wording NOT VERIFIED; minimise what you teach it. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Corrected memory with deletions confirmed. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Lock-out or orphaned access.** The only admin, key or recovery path belongs to a departed person or a dead account. Recovery: restore owner-held recovery first, rotate exposed credentials, and keep an exit/export copy you control.
- **Permission wider than the task.** A connection granted for reading can also send, delete or pay. Recovery: downgrade to read-only or the narrowest scope, re-test the workflow, and record the scope in a connection register.
- **Rule conflict nobody noticed.** Two standing rules contradict each other and the agent picks silently. Recovery: surface the conflict, decide which rule wins, rewrite both places, and date the change.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: corrected memory with deletions confirmed.
- [ ] Approval gate respected: secondary sources report model-training use unless you opt out, exact wording NOT VERIFIED; minimise what you teach it. Confirm the approval you gave matches what was actually executed.
- [ ] Recovery and export paths were actually exercised, not just documented.
- [ ] The connection/permission register matches what the provider's own settings pages show.
- [ ] A test action proves the narrowed scope still does the job — and cannot do more.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Least privilege by default: read before write, one account at a time, revoke what is no longer used.
- Passwords, one-time codes and recovery keys never pass through chat; use the documented vault/SSO path.
- Changes to who can approve, spend or see data are owner decisions, never agent defaults.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Connected-account and payment access creates substantial privacy and transaction risk. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: general availability is NOT VERIFIED (access has been invite/waitlist controlled).

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
