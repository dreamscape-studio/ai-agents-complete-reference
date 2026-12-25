# Composite workflow: Localise a product release into new languages

> Unofficial community example. Exact availability of each capability varies
> by plan, region, connected accounts and permissions. Adapt the steps to
> your tools; keep the approval and verification points.

**Capabilities combined:** Documents + spreadsheet + code + design

## Scenario

Localisation is more than translation: strings, dates, plural rules, layout expansion and cultural review decide whether a release feels native.

## Inputs to prepare

- Target languages, markets and which surfaces are in scope.
- String inventory, glossary and brand voice per language.
- Release date and native reviewer availability.
- Access to the accounts or files involved, connected through official
  flows — never passwords or secret keys in chat.
- A decision rule for approvals: what may proceed automatically and what
  always waits for you.

## Steps

1. Extract strings with context notes and screenshots for translators.
2. Agree glossary and tone before bulk translation begins.
3. Check layout with long translations, right-to-left text and date formats.
4. Have native speakers review real screens, not spreadsheets alone.
5. Test payments, addresses and legal text per market with local guidance.
6. Ship with a feedback channel per language and fix in the next cycle.

## Approvals

Approving translations, legal text and market launch. Nothing that sends, publishes, books, pays, deletes or shares
should happen outside the approval rule you set at the start.

## Failure handling

- **Machine translation of legal text:** use qualified human translation for binding content.
- **Text overflows buttons:** fix layout flexibility, not font size alone.
- **A term offends locally:** trust the native reviewer and update the glossary.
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
