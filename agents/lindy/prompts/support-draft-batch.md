# Lindy — Support draft batch

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Draft first responses from approved sources. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Draft first responses for these tickets: [list]. Use only these help sources: [sources], link the article you relied on, and escalate billing/legal/safety issues to [person] instead of drafting. Keep tone [tone]. I will approve each before sending; track which drafts I edit heavily.
```

## Customise

Help sources and escalation owner. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Add a macro suggestion when the same draft recurs three times.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
