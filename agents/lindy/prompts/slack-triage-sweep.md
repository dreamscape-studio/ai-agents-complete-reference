# Lindy — Slack triage sweep

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Clear a busy shared channel into owned items. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
In #[channel], review messages from the last [hours]. Group them by topic, name a human owner for each group from this map: [owner map], and post ONE summary linking each original thread. Draft replies where you can, but send nothing customer-facing without [approver]'s explicit yes. Flag anything mentioning money, deadlines today, or an unhappy customer at the top.
```

## Customise

Owner map and approver. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Ask for a private version first if the channel includes external guests.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
