# Lindy — Phone answering setup

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Bound what Lindy may say on its number. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Set up phone answering on your number with this script: greeting [text], identify as an AI assistant, answer only from this FAQ: [FAQ], otherwise take name, number, reason, and urgency and summarise to me immediately. Never quote prices or availability beyond the FAQ. Confirm the script back to me before going live.
```

## Customise

FAQ and greeting. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

After-hours variant with different message wording.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
