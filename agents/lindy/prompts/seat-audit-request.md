# Lindy — Seat audit request

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Find who is taking paid seats. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
List everyone who used you in Slack/Teams this month and therefore counts as an active user, with last-use date and what they used you for. Flag anyone inactive for [days]+ or who only reacted/asked once. Do not message them; this is for my billing review. Note: pricing pages conflicted, so I will verify seat price in Billing.
```

## Customise

Inactivity threshold. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Add: which channels generate the most casual seat-creating use.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
