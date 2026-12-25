---
name: exit-and-export
description: "Instinct skill: Exit and export readiness. You should be able to leave, or survive a shutdown, without losing your records."
---

# Instinct skill: Exit and export readiness

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You should be able to leave, or survive a shutdown, without losing your records.

## Inputs to gather first

- Open tasks
- Routines
- Confirmations
- Connected accounts
- Payment methods

## Workflow

1. List everything you would need if the service closed tomorrow
2. Copy confirmations and routines outside the agent
3. Rehearse revoking every connection and payment method
4. Confirm how cancellation and data deletion work before you need them

## Approval gate

Currently free does not mean forever free or forever available; exit readiness is cheap insurance.

## Evidence of done

Exported records, revocation checklist, and a cancellation path you understand

## Instinct-specific notes

Access has been invite/waitlist controlled and general availability is NOT VERIFIED. Instinct is currently $0 according to its terms revised 2026-11-17, with no published paid plan and fees possible later with notice; carrier charges and the cost of purchases may still apply. Connected access can be revoked, so keep your own register of what is connected and how to disconnect it.
## Worked example

Take a concrete case — a setup that has grown organically — several connected accounts, overlapping permissions, rules written at different times — and now needs one deliberate pass before more automation is layered on.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Open tasks.
- Routines.
- Confirmations.
- Connected accounts.
- Payment methods.

The ask, stated plainly: "You should be able to leave, or survive a shutdown, without losing your records." — with a ceiling of $90 where money is involved, a decision needed within 48 hours, and Friday as the hard deadline.

Instinct works the reversible steps first — in this skill that includes: rehearse revoking every connection and payment method. It reports options and evidence before any committing step, not after.

Approval moment: Currently free does not mean forever free or forever available; exit readiness is cheap insurance. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Exported records, revocation checklist, and a cancellation path you understand. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Rule conflict nobody noticed.** Two standing rules contradict each other and the agent picks silently. Recovery: surface the conflict, decide which rule wins, rewrite both places, and date the change.
- **Lock-out or orphaned access.** The only admin, key or recovery path belongs to a departed person or a dead account. Recovery: restore owner-held recovery first, rotate exposed credentials, and keep an exit/export copy you control.
- **Permission wider than the task.** A connection granted for reading can also send, delete or pay. Recovery: downgrade to read-only or the narrowest scope, re-test the workflow, and record the scope in a connection register.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: exported records, revocation checklist, and a cancellation path you understand.
- [ ] Approval gate respected: currently free does not mean forever free or forever available; exit readiness is cheap insurance. Confirm the approval you gave matches what was actually executed.
- [ ] The connection/permission register matches what the provider's own settings pages show.
- [ ] A test action proves the narrowed scope still does the job — and cannot do more.
- [ ] Recovery and export paths were actually exercised, not just documented.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Changes to who can approve, spend or see data are owner decisions, never agent defaults.
- Least privilege by default: read before write, one account at a time, revoke what is no longer used.
- Passwords, one-time codes and recovery keys never pass through chat; use the documented vault/SSO path.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Access has been invite/waitlist controlled and general availability is NOT VERIFIED. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: WhatsApp access is restricted in many countries, so channel availability for your number is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
