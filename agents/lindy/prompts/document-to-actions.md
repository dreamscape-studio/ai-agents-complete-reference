# Lindy — Document to actions

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Extract commitments from a long document. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Read [document]. Give me: (1) key claims with section references, (2) commitments with owners and dates, (3) contradictions or missing information, (4) proposed actions kept separate from the summary. Mark inferred items (inferred). This is not legal advice; flag clauses a human should review.
```

## Customise

Document and audience. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Contract variant: obligations table with notice periods.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
