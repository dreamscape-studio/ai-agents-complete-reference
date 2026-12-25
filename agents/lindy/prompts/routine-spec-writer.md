# Lindy — Routine spec writer

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Define a recurring routine before enabling it. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Turn this recurring task into a routine spec: [task]. Include trigger time, sources, output channel, silence condition (when to say nothing), approval gates, credit estimate band, review date, and how a human turns it off. Start report-only. Show me the spec before enabling anything.
```

## Customise

Task description. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Add a failure mode: what the routine does when a source is unavailable.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
