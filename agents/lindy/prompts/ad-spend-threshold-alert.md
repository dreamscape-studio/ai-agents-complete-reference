# Lindy — Ad-spend threshold alert

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Warn before spend drifts. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Check [ad accounts] daily. Alert me in #[channel] only if spend passes [threshold] or pace projects over [cap] this month. Include amount spent, pace, data timestamp, and your recommended action. Do not pause or change budgets yourself.
```

## Customise

Thresholds and accounts. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Weekly summary variant with cost per result if the data exists.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
