---
name: poke-pdf-table-extraction-requests
description: "Request tables from PDFs as structured data you can check cell by cell. Use with Poke when this exact situation recurs."
---

# Poke — PDF Table Extraction Requests

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: messaging-native use in familiar messaging apps; email and calendar management across Google and Microsoft accounts; reminders, proactive updates and Recipes; Poke Kitchen / MCP custom integrations; web search, tables/charts and PDF work per release notes; a claimable @poke.com address; and Poke Human errands on Ultra. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Request tables from PDFs as structured data you can check cell by cell.

## Inputs to provide

- PDF source
- table location
- output format
- spot-check plan

## Steps

1. Name the exact table and pages.
2. Request rows with source page per row.
3. Spot-check five cells against the PDF.
4. Reject the extraction if any checked cell is invented.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Extracted table with spot-check results. Check it against the source system, not only against Poke's own summary, and keep a copy outside Poke so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Free and Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter or slower mode (checked 2026-12-25).
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a weekly dashboard assembled from three systems that never quite agree with each other. The job: Request tables from PDFs as structured data you can check cell by cell.

- **Input — PDF source:** the 12 files added since Monday, named in the brief.
- **Input — Table location:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Output format:** short bullet list, plain language, no jargon, decisions first.
- **Input — Spot-check plan:** the current paid plan; entitlements checked in the account, not assumed.

Run: Poke works the method in order — name the exact table and pages; then request rows with source page per row; then spot-check five cells against the PDF. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): extracted table with spot-check results. In this scenario that arrives as control totals plus a hand-checked sample, with ambiguous records queued, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Reject the extraction if any checked cell is invented" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of pdf table extraction requests.
- **Failure:** Records are matched on a fuzzy key and two different entities merge into one. **Recovery:** match on stable identifiers, queue ambiguous matches, and never merge on name similarity alone; here that means pausing pdf table extraction requests and confirming pdf source with the owner before continuing.
- **Failure:** A portal or legacy screen changes layout and entries land in the wrong fields. **Recovery:** stop on any screen that does not match the expected layout, screenshot it, and queue the blocker; here that means pausing pdf table extraction requests and confirming pdf source with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: extracted table with spot-check results.
- [ ] Inputs actually used were the ones named (PDF source; table location; output format) — nothing extra was pulled in.
- [ ] Reconcile record counts and control totals between source and destination (for pdf table extraction requests, against pdf source).
- [ ] Hand-check a sample of rows end to end, including one edge case (for pdf table extraction requests, against pdf source).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.
- [ ] Uncertain, skipped or guessed items in pdf table extraction requests are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- A second check (sample or double-entry) is built in for anything that feeds money, payroll or compliance — in pdf table extraction requests this protects extracted table with spot-check results.
- Exports of personal or financial data are minimised, stored in their proper home, and never left in downloads folders.
- Record-changing steps pause for approval with the exact records and amounts shown; read-only pulls may proceed.
- Skill-specific boundary for pdf table extraction requests: stop and get an explicit yes from the user before sending a message in your name, spending credits or money, booking or cancelling, or widening a connected account's scope.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents web search, tables/charts and PDF generation/editing per release notes; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Poke
- [Poke overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
