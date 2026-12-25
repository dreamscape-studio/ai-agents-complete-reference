# Simular Sai — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | **Capabilities** | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Inc. or Sai. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Vendor benchmark and efficiency figures are labelled vendor-reported.

## Core model

1. **Describe** the outcome in plain language, as you would brief a capable new hire: what to look at, what to produce, where it goes.
2. **Review the task card** — Sai's step-by-step plan — before anything touches a real computer or spends credits.
3. **Watch In Motion / VM View**: the live screen of the assigned machine as it clicks and types.
4. **Answer only in "Sai Needs You"**: approvals, missing logins and decisions collect in one queue.
5. **Collect Completed Tasks**: Summary, Artifacts, History (every run) and Chat for refinement.

## Documented capability areas

- **Whole-desktop GUI work**: browsers, desktop apps, file systems, terminals; software with no API is the headline case.
- **Fleet dispatch**: several tasks/routines in parallel, each on its own private cloud computer with isolated sessions and logged-in accounts (Screens). Name machines by job (Sales, Research, Personal) to keep contexts apart.
- **Routines**: a sentence plus a cadence; edit by rewriting the sentence. Proven one-off tasks can be set recurring in one click.
- **Skills**: reusable written know-how (your format, rules, process) uploaded under Abilities → Skills and shareable across a team.
- **Tools**: one-click connections to integrated tools under Abilities → Tools; the full catalogue was NOT VERIFIED from pages checked.
- **Library**: uploads and outputs across all tasks in one place.
- **Example workloads named by Simular**: prospect lists (Apollo/Sales Navigator into a CRM), invoices into QuickBooks with unpaid tracking, marketing-dashboard weekly reports, status chasing and morning reports, file organisation, spreadsheet updates, document handling, research, lead sourcing, follow-up drafting, scheduling.
- **Sector pages**: SMB, enterprise, sales, finance, marketing, executives/operations, mainframe systems (3270/5250 terminals claimed), developers and agent builders. Treat sector claims as vendor positioning, not tested results.
- **Neuro-symbolic replay (vendor-reported)**: first run discovers the procedure with a model, later runs compile/replay it as code; Simular claims at least 90% fewer tokens on long-horizon repeat tasks and roughly 1.5x fewer model calls. NOT independently verified here.
- **Model flexibility (vendor-reported)**: routed mixture of frontier/specialist models; own API key, open-weight or on-prem model options are claimed — which plans include which option is NOT VERIFIED.

## Reading the OSWorld numbers (vendor-reported)

| Benchmark | Partial score | Binary success | Avg cost/task | Notes |
|---|---:|---:|---:|---|
| OSWorld 2.1 | 77.3% single run; 79.38% counting repeats | 41.7% | $14.34 | Published by Simular 2026-10-02; trajectories on Hugging Face |
| OSWorld 2.0 | 73.0% | 28.25% | $15.70 | 108 tasks taking skilled humans over an hour |
| OSWorld 1.0 (Agent S3, open source) | 72.6% vs 72.36% human baseline | — | — | Different, shorter task set; not comparable with 2.x |

Partial credit rewards progress; binary success is full completion. A 77% partial with 42% binary means many long tasks get most of the way and still need review — plan approval gates and artifact checks accordingly. Benchmark cost per task is an API-cost figure for those long tasks, not a quote for your routine.

## Delegating well

- One outcome per task card; split multi-outcome briefs yourself if the cards blur together.
- Name the machine, source, destination, format and the exact approval boundary in the brief.
- Run once watched, inspect artifacts/history, then set recurring — never schedule an unproven task.
- Prefer cloud machines for unattended/parallel work; BYOD when local files or logged-in sessions are required.
