# Composite workflow: Migrate a website without losing search traffic or content

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Web research + spreadsheet + documents + analytics

## Scenario

A site redesign or domain move risks broken URLs, lost rankings and missing pages unless redirects and checks are planned first.

## Inputs to prepare

- Current sitemap or URL export, analytics access and top landing pages.
- New site structure, launch date and who controls DNS and hosting.
- Content that must not change: legal pages, prices, contact details.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Inventory every URL with traffic, backlinks and its destination on the new site.
2. Build a redirect map, one row per old URL, reviewed before launch.
3. Check titles, headings, internal links and structured data on staging.
4. Test forms, checkout or sign-up flows end to end on staging.
5. Launch in a quiet window, then crawl for 404s and redirect chains.
6. Monitor search and analytics for two weeks against pre-launch baselines.

## Approvals

Approving the redirect map, DNS changes and launch timing. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Important URL has no destination:** create or map it before launch, never to the homepage by default.
- **Traffic drops after launch:** compare indexed pages and redirects before changing content.
- **Form breaks silently:** test submissions daily in the first week.
- **Any step produces a surprising result:** stop the chain, inspect the
  source data, and resume from the last verified step rather than pushing
  on and compounding the error.

## Verification checklist

- [ ] Outputs checked against the original sources, not just summaries.
- [ ] Totals, dates, names and recipients verified character by character
      where they matter.
- [ ] Approvals recorded for every send, publish, booking or payment.
- [ ] Records saved where you can find them later (confirmations, logs,
      final files), with dates.
- [ ] Follow-up reminders or reviews scheduled, or explicitly not needed.

## Variations

- **Smaller:** run only the first half as a read-only report before
  committing to action steps.
- **Recurring:** turn the verified steps into a scheduled routine with the
  same approval gates, and review the routine monthly.
- **Team version:** assign each step an owner and require evidence at the
  handoff points, as in
  [agent-team review and merge](composite-agent-team-review-merge.md).

See also: [Workflows overview](../docs/05-workflows.md) ·
[Limits and safety](../docs/06-limits-and-safety.md) ·
[Connector guides](../docs/connectors/README.md)
