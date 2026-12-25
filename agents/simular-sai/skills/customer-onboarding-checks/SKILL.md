---
name: simular-sai-customer-onboarding-checks
description: "Run customer onboarding checks across CRM, billing, and product admin in one pass. Use with Simular Sai when this exact situation recurs."
---

# Simular Sai — Customer Onboarding Checks

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Run customer onboarding checks across CRM, billing, and product admin in one pass.

## Inputs to provide

- new customer list
- systems
- checklist
- approver

## Steps

1. Verify records exist and match across systems.
2. Flag missing billing or access setup.
3. Draft welcome messages for approval.
4. Capture completion evidence per customer.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Onboarding check report. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Vendor-reported OSWorld 2.1 binary completion is about 41.7% (partial score 77.3% single run): long tasks still often need human rescue. These are vendor-reported figures, not independent proof.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): onboarding five new customers whose checklists are all stuck at different steps. The job: Run customer onboarding checks across CRM, billing, and product admin in one pass.

- **Input — New customer list:** the current list of 27 items, frozen at the start of the run.
- **Input — Systems:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Checklist:** the current list of 27 items, frozen at the start of the run (for checklist specifically, re-checked at run time).
- **Input — Approver:** Maya Chen (Northwind Studio), the only person who may approve changes.

Run: Simular Sai works the method in order — verify records exist and match across systems; then flag missing billing or access setup; then draft welcome messages for approval. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): onboarding check report. In this scenario that arrives as queue counts by category with drafts awaiting approval named, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Verify records exist and match across systems" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of customer onboarding checks.
- **Failure:** An angry or vulnerable customer gets a cheerful automated tone. **Recovery:** route emotional, legal or safety-related tickets to a human with the full thread attached; here that means pausing customer onboarding checks and confirming new customer list with the owner before continuing.
- **Failure:** Customer data from one ticket leaks into another customer's reply. **Recovery:** work one customer context at a time and check names/account details in every draft; for customer onboarding checks, re-check new customer list against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: onboarding check report.
- [ ] Inputs actually used were the ones named (new customer list; systems; checklist) — nothing extra was pulled in.
- [ ] Confirm closures have resolution evidence, not just sent replies (for customer onboarding checks, against new customer list).
- [ ] Check queue counts by category match the support system itself (for customer onboarding checks, against new customer list).
- [ ] Boundary held: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
- [ ] Uncertain, skipped or guessed items in customer onboarding checks are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Refunds, credits and account changes are approval-gated with amounts shown — in customer onboarding checks this protects onboarding check report.
- Replies are drafts for approval until a long clean track record earns narrow auto-send for named categories.
- Customer personal and account data stays inside the support system; summaries shared onwards are minimised.
- Skill-specific boundary for customer onboarding checks: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.

## Capability grounding and NOT VERIFIED

This skill relies on whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: enterprise SSO/RBAC/SOC 2 claims, retention periods and subprocessors were NOT VERIFIED in this pass. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Simular Sai
- [Simular Sai overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
