# Lindy — Reschedule with options

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Move a meeting without dropping people. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Move [meeting] from [old time]. Required: [names]. Optional: [names]. Propose two new slots that keep all required attendees, say who optional would be lost in each, and do not cancel the original until I pick one. Notify attendees with what changed and why in one sentence.
```

## Customise

Required vs optional lists. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

If no slot works this week, propose next week and say what blocks this week.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
