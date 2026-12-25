# Simular Sai — checklists

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | **Checklists** | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Inc. or Sai. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Vendor benchmark and efficiency figures are labelled vendor-reported.

Original checklists for Sai's approval-first, fleet-of-computers model. Full library: [checklists/README.md](checklists/README.md).

## Before approving a task card

- [ ] Outcome is single, concrete and matches what I asked for
- [ ] Machine is the right trust zone (personal / sales / finance never mixed)
- [ ] Sources and destination are the exact apps/files I meant
- [ ] Send/pay/delete/publish/sign-in steps sit behind approval
- [ ] "If blocked" behaviour is queue-and-report, not guess
- [ ] Artifact will carry evidence (source values/links, change list)

## Before setting a task recurring

- [ ] At least one watched run produced a correct artifact
- [ ] Corrections from that run are written into the brief or a Skill
- [ ] Cadence, timezone and holiday behaviour are explicit
- [ ] Approval owner and phone channel are tested
- [ ] Credit cost per run is measured, with a budget/alert
- [ ] Pause procedure is known and rehearsed

## Before BYOD (own Mac/Windows)

- [ ] Sai Agent installed from the official flow, signed in, permissions granted deliberately
- [ ] Machine will stay awake and online for the run window
- [ ] Personal notifications/files on that desktop are acceptable for an agent to see
- [ ] Sensitive apps are closed or approval-gated

## After any unattended run

- [ ] Summary matches Artifacts; History shows no silent retries gone wrong
- [ ] Approval queue is empty or every item is decided
- [ ] Credits used are within budget; anomalies explained
- [ ] Defects become brief/Skill edits before the next run
