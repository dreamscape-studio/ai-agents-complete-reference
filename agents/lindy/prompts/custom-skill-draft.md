# Lindy — Custom skill draft

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Write a bounded skill from a workflow. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Draft a custom skill for this workflow: [workflow]. Include trigger, inputs, steps, approval gates for any send/spend/write, evidence of done, refusal shape (what it declines and the exact wording), and three test cases including one adversarial case. Keep it specific to Slack and our connected tools: [tools].
```

## Customise

Workflow and tools. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Ask for a shorter version a new teammate can read in two minutes.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
