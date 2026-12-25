---
name: hark-pro-slide-deck-from-brief
description: Turn a brief into slides via Hark while keeping numbers traceable to sources.
---

# Slide Deck From Brief (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Turn a brief into slides via Hark while keeping numbers traceable to sources.

## Hark surface
Slide creation (documented). Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Give the audience, decision the deck must support, and the source for every number
2. Ask for speaker notes that flag uncertain figures
3. Check charts against source data, not against the previous slide

## Approval gate
Sending the deck externally. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Deck file plus a source list mapping each figure to its origin. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Charts that rescale axes to flatter a trend. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a client-facing deliverable with a fixed deadline, an existing house style it must match, and two sections whose facts only the owner can confirm.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The ask, stated plainly: "Turn a brief into slides via Hark while keeping numbers traceable to sources." — with a ceiling of £40 where money is involved, a decision needed within 48 hours, and Monday as the hard deadline.

Hark Pro works the reversible steps first — in this skill that includes: ask for speaker notes that flag uncertain figures. It reports options and evidence before any committing step, not after.

Approval moment: Sending the deck externally. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Deck file plus a source list mapping each figure to its origin. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Charts that rescale axes to flatter a trend. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Polished but factually wrong.** Fluent output carries invented numbers, names or claims. Recovery: fact-check every load-bearing statement against source material, mark unverifiable items, and never let design polish substitute for verification.
- **Style and brand drift.** Fonts, tone or claims wander from the approved identity. Recovery: diff against the brand/style reference, correct the drift in one numbered revision pass, and pin the reference into the brief.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: deck file plus a source list mapping each figure to its origin.
- [ ] Approval gate respected: sending the deck externally. Confirm the approval you gave matches what was actually executed.
- [ ] The artefact matches the agreed format, length and style reference.
- [ ] Licences/provenance for media elements are recorded with the deliverable.
- [ ] Facts, numbers and names in the final artefact match their sources.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Nothing is published or sent to clients/audiences without approval of the final artefact itself.
- Real people's likeness, voice or words are used only with their consent and within the agreed scope.
- Confidential source material pasted into the task is minimised; client data never becomes training fodder by default — check the documented data terms.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Slide creation (documented). Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: usage limits are described only as multiples, not concrete quotas, so exact headroom for a long run is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
