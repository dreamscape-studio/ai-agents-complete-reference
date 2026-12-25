# Lindy — Client report draft

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Assemble a report a human still approves. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Draft the [month] report for [client] from [sources] using this template: [template]. Date every figure, mark missing data as MISSING instead of estimating, and keep commentary factual. Route the draft to [account owner] for approval; do not send it to the client.
```

## Customise

Template and sources. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Add a 'changes since last month' section computed from both reports.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
