# Lindy — Thread handoff summary

[Lindy overview](../README.md) | [prompts index](../prompts/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

## Purpose

Move work without losing commitments. Written for Lindy's teammate model — Slack/Teams plus connected inbox, calendar, CRM and documents — with approval gates kept inside the prompt.

## Copy-ready prompt

```text
Summarise thread [link] for handoff to [person]: decisions with links to original wording, open questions, owners and dates, and unknowns marked unknown. Post the handoff in [destination], name the new owner, and close the old thread with a pointer. Paraphrase nothing that was a commitment; link it.
```

## Customise

Thread and destination. Replace every bracket before sending; a bracket left in is an instruction Lindy must guess at.

## Variant

Customer variant: external-safe version with internals removed.

## Check the result

Verify the evidence Lindy returns (record link, sent copy, confirmation) in the source tool. Lindy's own documentation warns it can make mistakes; a fluent summary is not proof.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
