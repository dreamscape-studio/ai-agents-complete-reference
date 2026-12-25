---
name: hark-pro-panel-spec-writing
description: Describe a custom Panel precisely enough that the generated mini-app shows the right numbers first.
---

# Panel Spec Writing (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Describe a custom Panel precisely enough that the generated mini-app shows the right numbers first.

## Hark surface
Custom Panels. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Name the data source, refresh expectation and the single number that matters most
2. Specify empty-state and stale-data behaviour, not just the happy view
3. List what the Panel must never do, such as placing orders from a tap

## Approval gate
Connecting a new data source (for example Strava, Spotify or Venmo examples named by Hark) to feed the Panel. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Panel description, data source, and a check that displayed values match the source app. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
A Panel that looks live but silently shows cached values; demand a visible updated-at time. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Take a concrete case — a setup that has grown organically — several connected accounts, overlapping permissions, rules written at different times — and now needs one deliberate pass before more automation is layered on.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The ask, stated plainly: "Describe a custom Panel precisely enough that the generated mini-app shows the right numbers first." — with a ceiling of $90 where money is involved, a decision needed inside ten days, and Saturday as the hard deadline.

Hark Pro works the reversible steps first — in this skill that includes: specify empty-state and stale-data behaviour, not just the happy view. It reports options and evidence before any committing step, not after.

Approval moment: Connecting a new data source (for example Strava, Spotify or Venmo examples named by Hark) to feed the Panel. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Panel description, data source, and a check that displayed values match the source app. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** A Panel that looks live but silently shows cached values; demand a visible updated-at time. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Lock-out or orphaned access.** The only admin, key or recovery path belongs to a departed person or a dead account. Recovery: restore owner-held recovery first, rotate exposed credentials, and keep an exit/export copy you control.
- **Permission wider than the task.** A connection granted for reading can also send, delete or pay. Recovery: downgrade to read-only or the narrowest scope, re-test the workflow, and record the scope in a connection register.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: panel description, data source, and a check that displayed values match the source app.
- [ ] Approval gate respected: connecting a new data source (for example Strava, Spotify or Venmo examples named by Hark) to feed the Panel. Confirm the approval you gave matches what was actually executed.
- [ ] The connection/permission register matches what the provider's own settings pages show.
- [ ] A test action proves the narrowed scope still does the job — and cannot do more.
- [ ] Recovery and export paths were actually exercised, not just documented.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Changes to who can approve, spend or see data are owner decisions, never agent defaults.
- Least privilege by default: read before write, one account at a time, revoke what is no longer used.
- Passwords, one-time codes and recovery keys never pass through chat; use the documented vault/SSO path.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Custom Panels. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: independent verification of computer-use performance claims is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
