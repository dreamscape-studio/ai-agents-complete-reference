# Lindy — Pipeline hygiene report

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Clean CRM stages with evidence. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Review [pipeline] for deals with no activity in [days]+ days, missing required fields, or stage evidence that contradicts recent email/meeting notes. Propose changes with evidence links. Do not move any deal past [stage] without my approval. Report to [owner] weekly.
```

## Customise

Stale threshold and stage gate. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Forecast variant: which deals support this month's number, with evidence.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
