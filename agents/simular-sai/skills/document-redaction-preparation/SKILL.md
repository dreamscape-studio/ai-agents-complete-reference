---
name: simular-sai-document-redaction-preparation
description: "Prepare documents for redaction by flagging sensitive passages for human review. Use with Simular Sai when this exact situation recurs."
---

# Simular Sai — Document Redaction Preparation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Prepare documents for redaction by flagging sensitive passages for human review.

## Inputs to provide

- documents
- sensitive categories
- reviewer
- output rules

## Steps

1. Flag passages matching sensitive categories.
2. Propose redactions with reasons.
3. Human applies and verifies redactions.
4. Keep originals in governed storage.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Redaction proposal pack. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Sai Unlimited ($500/month) is fair-use, one workspace, and heavy use may shift to an efficiency-optimized mode; fair-use thresholds are NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): reviewing who and what can reach a shared workspace before a new collaborator joins. The job: Prepare documents for redaction by flagging sensitive passages for human review.

- **Input — Documents:** the 12 files added since Monday, named in the brief.
- **Input — Sensitive categories:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Reviewer:** Priya Nair (Marina Dental), the only person who may approve changes.
- **Input — Output rules:** the written rules in the brief; anything ambiguous is queued, not guessed.

Run: Simular Sai works the method in order — flag passages matching sensitive categories; then propose redactions with reasons; then human applies and verifies redactions. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): redaction proposal pack. In this scenario that arrives as a register entry: what is connected, with what scope, since when, and how to revoke it, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Flag passages matching sensitive categories" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of document redaction preparation.
- **Failure:** A sign-in prompt or approval request is actually phishing dressed as the service. **Recovery:** reach the service through its known address/app yourself; never approve a sign-in you did not just initiate; for document redaction preparation, re-check documents against the source before re-running.
- **Failure:** A connection is granted broader scope than the task needs (full mailbox instead of one folder, write instead of read). **Recovery:** grant the narrowest scope first, test, and widen only against a named need; record what was granted and why; in document redaction preparation specifically, compare the result with the evidence expected (redaction proposal pack) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: redaction proposal pack.
- [ ] Inputs actually used were the ones named (documents; sensitive categories; reviewer) — nothing extra was pulled in.
- [ ] List active connections/sessions in the service itself and match them against your register (for document redaction preparation, against documents).
- [ ] Open an exported file and confirm it contains the records you would need if the service vanished (for document redaction preparation, against documents).
- [ ] Boundary held: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
- [ ] Uncertain, skipped or guessed items in document redaction preparation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents — in document redaction preparation this protects redaction proposal pack.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Keep your own register of what is connected and your own copies of critical records, so exit is always possible.
- Skill-specific boundary for document redaction preparation: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.

## Capability grounding and NOT VERIFIED

Documented basis: the example workloads Simular itself names (invoices into accounting with unpaid tracking, prospect lists into a CRM, dashboard reports, status chasing, spreadsheet and document work) (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: enterprise SSO/RBAC/SOC 2 claims, retention periods and subprocessors were NOT VERIFIED in this pass. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Simular Sai
- [Simular Sai overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
