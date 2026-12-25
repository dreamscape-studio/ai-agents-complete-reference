# Simular Sai — prompts

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | **Prompts** | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Inc. or Sai. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Vendor benchmark and efficiency figures are labelled vendor-reported.

Original prompts written for Sai's documented loop (task card → VM View → approval queue → artifacts). Replace bracketed parts. Full library: [prompts/README.md](prompts/README.md).

## Morning status sweep

```text
On the [Operations] cloud computer, review [Slack channel], [Gmail label] and [tracker]
for explicit commitments made since [date]. Build one prioritised list with owner,
deadline and source link for each item. Do not invent owners or deadlines; mark
missing ones as MISSING. Save it as [file] and stop. Do not message anyone.
```

## Invoice intake (draft only)

```text
Open [inbox/folder]. For each invoice PDF, enter vendor, invoice number, date, total
and due date into [QuickBooks/accounting app] as a draft/unpaid entry, and log the
same fields in [spreadsheet]. If a total does not match the line items, stop that
invoice and put it in Sai Needs You with the discrepancy. Never pay anything.
```

## Dashboard report rebuild

```text
Pull [metric A] from [dashboard 1] and [metric B] from [dashboard 2] for [period].
Rebuild [report file] in the same layout as last week, show your source values in a
separate tab, and flag any figure that moved more than [x]% week over week.
Draft only: do not send or publish.
```

## Prospect list enrichment

```text
From [Apollo/Sales Navigator list], take companies matching [criteria]. For each,
record [fields] into [CRM/spreadsheet], deduplicate against existing rows, and mark
rows you could not verify. Draft outreach text in a separate column; do not send.
```

## File organisation

```text
In [folder], rename files to [pattern] and move them into [subfolder rule]. First
produce a preview list of every rename/move and wait for my approval. Never delete
or overwrite; if a target name exists, suffix it and report the collision.
```

## Prompt rules that matter on Sai

- Name the machine, source, destination and format; Sai cannot read your mind about which desktop you mean.
- State the approval boundary in the brief itself ("draft only", "never pay", "stop and ask").
- Ask for source values/links in the artifact so review is checking, not re-doing.
- One outcome per task; use parallel dispatch for independent outcomes.
