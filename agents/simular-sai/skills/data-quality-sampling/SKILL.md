---
name: simular-sai-data-quality-sampling
description: "Sample data quality across systems and quantify error rates by field. Use with Simular Sai when this exact situation recurs."
---

# Simular Sai — Data Quality Sampling

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Sample data quality across systems and quantify error rates by field.

## Inputs to provide

- systems
- fields
- sample size
- error definitions

## Steps

1. Sample records per system.
2. Verify fields against sources.
3. Compute error rate per field.
4. Propose cleanup routines from worst fields.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Data quality sample report. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- BYOD runs need the Sai Agent installed and running and the machine awake; sleep interrupts work mid-task. No macOS cloud computer is documented.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a weekly dashboard assembled from three systems that never quite agree with each other. The job: Sample data quality across systems and quantify error rates by field.

- **Input — Systems:** the narrow version covering Omar Haddad's items only, widened later if it works.
- **Input — Fields:** the narrow version covering Omar Haddad's items only, widened later if it works (for fields specifically, re-checked at run time).
- **Input — Sample size:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Error definitions:** the current, dated version from Alder & Co., not last month's copy.

Run: Simular Sai works the method in order — sample records per system; then verify fields against sources; then compute error rate per field. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): data quality sample report. In this scenario that arrives as control totals plus a hand-checked sample, with ambiguous records queued, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Verify fields against sources" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of data quality sampling.
- **Failure:** A portal or legacy screen changes layout and entries land in the wrong fields. **Recovery:** stop on any screen that does not match the expected layout, screenshot it, and queue the blocker; for data quality sampling, re-check systems against the source before re-running.
- **Failure:** A formula or mapping error propagates silently through every row of the output. **Recovery:** validate totals and a hand-checked sample before trusting the batch; a wrong rule is worse than a wrong row; here that means pausing data quality sampling and confirming systems with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: data quality sample report.
- [ ] Inputs actually used were the ones named (systems; fields; sample size) — nothing extra was pulled in.
- [ ] Reconcile record counts and control totals between source and destination (for data quality sampling, against systems).
- [ ] Confirm ambiguous or failed items are queued with reasons, not dropped (for data quality sampling, against systems).
- [ ] Boundary held: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
- [ ] Uncertain, skipped or guessed items in data quality sampling are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Exports of personal or financial data are minimised, stored in their proper home, and never left in downloads folders — in data quality sampling this protects data quality sample report.
- A second check (sample or double-entry) is built in for anything that feeds money, payroll or compliance.
- Record-changing steps pause for approval with the exact records and amounts shown; read-only pulls may proceed.
- Skill-specific boundary for data quality sampling: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.

## Capability grounding and NOT VERIFIED

This skill relies on whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Simular Sai
- [Simular Sai overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
