# Lindy — Inbox backlog sweep

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Find the urgent mail inside a backlog. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Review my inbox backlog ([period]). Cluster by sender and topic with counts. Surface first anything with a deadline, money, or a named VIP ([VIP list]). Draft replies for the top three clusters. Archive only these pre-approved categories: [categories]. Delete nothing.
```

## Customise

VIP list and archive categories. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Ask for a sender-frequency table to design permanent rules.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
