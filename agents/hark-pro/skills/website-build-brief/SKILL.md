---
name: hark-pro-website-build-brief
description: Brief Hark to build a small website from a description, with content accuracy checked before anything is public.
---

# Website Build Brief (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Brief Hark to build a small website from a description, with content accuracy checked before anything is public.

## Hark surface
Website building (documented). Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Provide purpose, audience, pages, and facts that must appear verbatim
2. Ban invented testimonials, prices and credentials explicitly
3. Review on a phone-sized view, since most visitors arrive there

## Approval gate
Publishing, connecting a domain, or adding payment buttons. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Preview link, page list, and a fact-check pass against supplied sources. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
A polished site with subtly wrong opening hours or prices. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a first working version needed for real users to try, with three must-have flows, a hard list of non-goals, and a review point before anything is published or connected to live data.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The instruction names the outcome ("Brief Hark to build a small website from a description, with content accuracy checked before anything is public."), the ceiling (£120 where money applies), the decision point (inside ten days) and the deadline (Tuesday).

Hark Pro works the reversible steps first — in this skill that includes: ban invented testimonials, prices and credentials explicitly. It reports options and evidence before any committing step, not after.

Approval moment: Publishing, connecting a domain, or adding payment buttons. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Preview link, page list, and a fact-check pass against supplied sources. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** A polished site with subtly wrong opening hours or prices. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Over-broad permissions wired in early.** A connector, API key or desktop permission grants far more than the task needs. Recovery: revoke and re-issue with least privilege, audit what was touched, and keep the narrow scope as the standing rule.
- **Unreviewed code or content published.** The artefact ships with the agent's summary as the only review. Recovery: pull it back behind the gate, review the artefact itself (diff, build, pages), and publish only after the checklist passes.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: preview link, page list, and a fact-check pass against supplied sources.
- [ ] Approval gate respected: publishing, connecting a domain, or adding payment buttons. Confirm the approval you gave matches what was actually executed.
- [ ] The built artefact itself was opened/run and the must-have flows exercised, not just described.
- [ ] Permissions granted match the least-privilege list agreed in the brief.
- [ ] Known defects and untested areas are listed explicitly beside the deliverable.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Generated code and assets are checked for licence and provenance before commercial use; unknown-origin material stays out.
- Nothing is deployed, published or connected to production accounts without explicit approval naming the target.
- Secrets and API keys live in the documented vault/secret store, never in prompts, code or chat.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

This skill rests on documented Hark Pro capabilities in [capabilities](../../capabilities.md): "Website research, ordering, form completion, website building and slide creation". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: usage limits are described only as multiples, not concrete quotas, so exact headroom for a long run is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
