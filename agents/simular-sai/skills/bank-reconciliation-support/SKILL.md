---
name: simular-sai-bank-reconciliation-support
description: "Support bank reconciliation by matching statement lines to ledger entries, exceptions first. Use with Simular Sai when this exact situation recurs."
---

# Simular Sai — Bank Reconciliation Support

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Support bank reconciliation by matching statement lines to ledger entries, exceptions first.

## Inputs to provide

- bank statements
- ledger access
- matching rules
- reviewer

## Steps

1. Match lines by amount, date and reference.
2. Flag unmatched and duplicate entries.
3. Draft journal entries for approval.
4. You post adjustments yourself.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Reconciliation with exception list. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Sai Unlimited ($500/month) is fair-use, one workspace, and heavy use may shift to an efficiency-optimized mode; fair-use thresholds are NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a small studio closing its books on the last Friday of the month, with one disputed charge in the mix. The job: Support bank reconciliation by matching statement lines to ledger entries, exceptions first.

- **Input — Bank statements:** the 12 files added since Monday, named in the brief.
- **Input — Ledger access:** the current, dated version from Northwind Studio, not last month's copy.
- **Input — Matching rules:** the written rules in the brief; anything ambiguous is queued, not guessed.
- **Input — Reviewer:** Priya Nair (Helios Labs), the only person who may approve changes.

Run: Simular Sai works the method in order — match lines by amount, date and reference; then flag unmatched and duplicate entries; then draft journal entries for approval. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): reconciliation with exception list. In this scenario that arrives as a short table of charges/entries with duplicates and exceptions flagged separately, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Match lines by amount, date and reference" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of bank reconciliation support.
- **Failure:** A total is accepted even though the line items sum to a different amount (tax or a discount applied twice). **Recovery:** stop that item, show both figures side by side, and queue it for a human decision instead of forcing a match; here that means pausing bank reconciliation support and confirming bank statements with the owner before continuing.
- **Failure:** A duplicate of an already-recorded charge is entered again under a slightly different description. **Recovery:** search by amount plus date before creating anything new; if a near-match exists, link to it and ask; for bank reconciliation support, re-check bank statements against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: reconciliation with exception list.
- [ ] Inputs actually used were the ones named (bank statements; ledger access; matching rules) — nothing extra was pulled in.
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for bank reconciliation support, against bank statements).
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for bank reconciliation support, against bank statements).
- [ ] Boundary held: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
- [ ] Uncertain, skipped or guessed items in bank reconciliation support are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount — in bank reconciliation support this protects reconciliation with exception list.
- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- Skill-specific boundary for bank reconciliation support: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.

## Capability grounding and NOT VERIFIED

Documented basis: whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): regulated data needs Enterprise terms, a DPA and retention answers first — marketing claims are not compliance evidence (NOT VERIFIED for lower plans).

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Simular Sai
- [Simular Sai overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
