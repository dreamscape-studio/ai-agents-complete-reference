# Lindy — Spreadsheet update proposal

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Update a sheet from email safely. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
From emails by [allowlisted senders] this week, propose updates to [sheet] using this column map: [map]. Show before/after per cell with the source email link. Write nothing until I approve. Flag any figure moving more than [percent] and never overwrite formulas.
```

## Customise

Column map and threshold. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Monthly close variant with a change log tab.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
