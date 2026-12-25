---
name: simular-sai-price-book-update-verification
description: "Verify price-book updates landed correctly across store, CRM, and quoting tools. Use with Simular Sai when this exact situation recurs."
---

# Simular Sai — Price Book Update Verification

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Verify price-book updates landed correctly across store, CRM, and quoting tools.

## Inputs to provide

- price book
- systems list
- effective date
- sample products

## Steps

1. Sample products per system after update.
2. Compare prices against the book.
3. Flag stale or rounded prices.
4. Capture evidence screens.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Price verification report. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- BYOD runs need the Sai Agent installed and running and the machine awake; sleep interrupts work mid-task. No macOS cloud computer is documented.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a month-end pile-up where three supplier invoices, a card charge and a renewal all land in the same week. The job: Verify price-book updates landed correctly across store, CRM, and quoting tools.

- **Input — Price book:** $300 for the month, with $86 already used.
- **Input — Systems list:** the current list of 14 items, frozen at the start of the run.
- **Input — Effective date:** the next 14 days only, then review.
- **Input — Sample products:** the narrow version covering Lena Fischer's items only, widened later if it works.

Run: Simular Sai works the method in order — sample products per system after update; then compare prices against the book; then flag stale or rounded prices. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): price verification report. In this scenario that arrives as a short table of charges/entries with duplicates and exceptions flagged separately, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Compare prices against the book" goes wrong in that the commitment step goes ahead on stale terms — price, availability or approval has moved since the brief. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of price book update verification.
- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; here that means pausing price book update verification and confirming price book with the owner before continuing.
- **Failure:** A payment destination or bank detail differs from the one on file. **Recovery:** treat any changed destination as a fraud signal: verify through a channel you already trust, never the message that announced the change; here that means pausing price book update verification and confirming price book with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: price verification report.
- [ ] Inputs actually used were the ones named (price book; systems list; effective date) — nothing extra was pulled in.
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for price book update verification, against price book).
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for price book update verification, against price book).
- [ ] Boundary held: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
- [ ] Uncertain, skipped or guessed items in price book update verification are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed — in price book update verification this protects price verification report.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- Skill-specific boundary for price book update verification: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.

## Capability grounding and NOT VERIFIED

Documented basis: whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Simular Sai
- [Simular Sai overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
