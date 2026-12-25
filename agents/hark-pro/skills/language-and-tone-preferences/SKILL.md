---
name: hark-pro-language-and-tone-preferences
description: Set language, formality and message length so drafts sound like you on a good day.
---

# Language And Tone Preferences (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Set language, formality and message length so drafts sound like you on a good day.

## Hark surface
Memory. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Provide two or three example messages you wrote
2. Define contexts: family, work, merchants, officials
3. Review drafts against examples for the first month

## Approval gate
Sending in a language you cannot proofread for consequential matters. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Tone guide stored and sample drafts approved. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Fluent but wrong-register messages to officials. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a setup that has grown organically — several connected accounts, overlapping permissions, rules written at different times — and now needs one deliberate pass before more automation is layered on.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The instruction names the outcome ("Set language, formality and message length so drafts sound like you on a good day."), the ceiling ($90 where money applies), the decision point (inside ten days) and the deadline (Friday).

Hark Pro works the reversible steps first — in this skill that includes: define contexts: family, work, merchants, officials. It reports options and evidence before any committing step, not after.

Approval moment: Sending in a language you cannot proofread for consequential matters. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Tone guide stored and sample drafts approved. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Fluent but wrong-register messages to officials. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Rule conflict nobody noticed.** Two standing rules contradict each other and the agent picks silently. Recovery: surface the conflict, decide which rule wins, rewrite both places, and date the change.
- **Lock-out or orphaned access.** The only admin, key or recovery path belongs to a departed person or a dead account. Recovery: restore owner-held recovery first, rotate exposed credentials, and keep an exit/export copy you control.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: tone guide stored and sample drafts approved.
- [ ] Approval gate respected: sending in a language you cannot proofread for consequential matters. Confirm the approval you gave matches what was actually executed.
- [ ] Recovery and export paths were actually exercised, not just documented.
- [ ] The connection/permission register matches what the provider's own settings pages show.
- [ ] A test action proves the narrowed scope still does the job — and cannot do more.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Changes to who can approve, spend or see data are owner decisions, never agent defaults.
- Least privilege by default: read before write, one account at a time, revoke what is no longer used.
- Passwords, one-time codes and recovery keys never pass through chat; use the documented vault/SSO path.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Memory. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: independent verification of computer-use performance claims is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
