# Lindy — Memory audit

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

See and correct what Lindy remembers. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
List everything you remember about our team, customers, and my preferences, grouped and dated, with the source of each item. Mark anything older than [months] or contradicted by newer information. I will mark deletions; confirm each deletion explicitly.
```

## Customise

Age threshold. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Per-person variant for one customer or teammate.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
