---
name: simular-sai-ecommerce-listing-quality-check
description: "Check marketplace and store listings for errors, stale prices, and missing attributes. Use with Simular Sai when this exact situation recurs."
---

# Simular Sai — Ecommerce Listing Quality Check

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Check marketplace and store listings for errors, stale prices, and missing attributes.

## Inputs to provide

- listing export
- quality rules
- price sources
- approver

## Steps

1. Compare listings against catalogue data.
2. Flag errors and stale prices with evidence.
3. Draft corrections for approval.
4. Verify fixes after publishing approval.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Listing quality report. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Credit expiry, rollover, top-up unit price and per-minute computer rates are NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a small shop reconciling stock after a weekend of marketplace sales. The job: Check marketplace and store listings for errors, stale prices, and missing attributes.

- **Input — Listing export:** the current list of 27 items, frozen at the start of the run.
- **Input — Quality rules:** the written rules in the brief; anything ambiguous is queued, not guessed.
- **Input — Price sources:** $300 for the month, with $86 already used.
- **Input — Approver:** Lena Fischer (Fernwood Clinic), the only person who may approve changes.

Run: Simular Sai works the method in order — compare listings against catalogue data; then flag errors and stale prices with evidence; then draft corrections for approval. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): listing quality report. In this scenario that arrives as a reconciliation between systems with every difference explained by name, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Compare listings against catalogue data" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of ecommerce listing quality check.
- **Failure:** An exception (damaged, returned, short-shipped) is forced into the normal flow and corrupts the records. **Recovery:** queue exceptions with photos/evidence for a human decision instead of normalising them away; here that means pausing ecommerce listing quality check and confirming listing export with the owner before continuing.
- **Failure:** A supplier changes price, pack size or bank details and the order goes through on old assumptions. **Recovery:** re-confirm price and destination at order time; changed bank details are verified out of band; for ecommerce listing quality check, re-check listing export against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: listing quality report.
- [ ] Inputs actually used were the ones named (listing export; quality rules; price sources) — nothing extra was pulled in.
- [ ] Confirm exception items are queued with evidence, not silently closed (for ecommerce listing quality check, against listing export).
- [ ] Open one changed listing/order as a customer would see it (for ecommerce listing quality check, against listing export).
- [ ] Boundary held: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
- [ ] Uncertain, skipped or guessed items in ecommerce listing quality check are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Orders, payments and published listing changes are approval-gated with totals and destinations shown — in ecommerce listing quality check this protects listing quality report.
- Supplier bank-detail changes are treated as a fraud signal until verified through a known channel.
- Customer personal data from orders stays in the order system; it is not copied into chats or spreadsheets unnecessarily.
- Skill-specific boundary for ecommerce listing quality check: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.

## Capability grounding and NOT VERIFIED

This skill relies on whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: the full one-click Tools catalogue was NOT VERIFIED from the pages checked. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Simular Sai
- [Simular Sai overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
