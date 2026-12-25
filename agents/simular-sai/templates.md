# Simular Sai — templates

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | **Templates** | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Inc. or Sai. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Vendor benchmark and efficiency figures are labelled vendor-reported.

Original templates for briefing, reviewing and governing Sai work. Full library: [templates/README.md](templates/README.md).

## Task brief template

```text
Machine: [cloud Windows/Linux name, or BYOD device]
Outcome: [single finished result]
Sources: [apps, portals, files, labels — exact names]
Destination: [file/app/record, exact format]
Rules: [dedupe, naming, thresholds, what counts as verified]
Approval boundary: Sai may read/draft freely; stop before [send/pay/delete/publish/sign-in]
If blocked: put the exact blocker in Sai Needs You; do not guess [owners/amounts/dates]
Evidence: artifact must include [source links/values] and a change list
Cadence: [one-off / schedule], first run watched
```

## Routine charter template

```text
Routine name / machine / cadence / owner:
Proven one-off run it was promoted from (date + artifact):
Inputs that may change between runs:
Approval boundary and who can approve (app / iMessage / SMS / Telegram):
Failure behaviour: retry once / stop and queue / skip item and report
Credit budget per run and alert threshold:
Review rhythm: who checks History, how often, what triggers a pause
```

## Approval decision template

```text
Task / machine / requested action:
What changes if approved (exact records, amounts, recipients):
Evidence attached (artifact, source values, screenshot in VM View):
Reversible? How, and by whom:
Decision: approve / reject / approve with edit — reason:
```

## Weekly fleet review template

```text
Per machine: routines run, approvals waited, failures, credits used
Artifacts spot-checked (n of m) and defects found:
Routines to pause, re-brief, or promote from one-off:
Skills to write/update from this week's corrections:
```
