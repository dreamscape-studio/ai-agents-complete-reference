---
name: simular-sai-contract-renewal-extraction
description: "Extract renewal dates, notice periods, and price clauses from contract documents into a register. Use with Simular Sai when this exact situation recurs."
---

# Simular Sai — Contract Renewal Extraction

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Extract renewal dates, notice periods, and price clauses from contract documents into a register.

## Inputs to provide

- contract folder
- extraction fields
- register format
- reviewer

## Steps

1. Extract fields with page pointers per contract.
2. Flag auto-renewal and notice clauses.
3. Table upcoming deadlines.
4. You verify sample extractions.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Renewal register with pointers. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Paid entry is $50/month for 50,000 credits in the dated snapshot; the free Explore daily credit amount is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): extracting renewal and notice dates from a folder of supplier contracts before budget season. The job: Extract renewal dates, notice periods, and price clauses from contract documents into a register.

- **Input — Contract folder:** ~/Documents/Archive/2025.
- **Input — Extraction fields:** alert only, no draft or booking, until the first week proves precision.
- **Input — Register format:** short bullet list, plain language, no jargon, decisions first.
- **Input — Reviewer:** Priya Nair (Kite Logistics), the only person who may approve changes.

Run: Simular Sai works the method in order — extract fields with page pointers per contract; then flag auto-renewal and notice clauses; then table upcoming deadlines. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): renewal register with pointers. In this scenario that arrives as a register with each date/term quoted from its clause, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Extract fields with page pointers per contract" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of contract renewal extraction.
- **Failure:** A summary of terms omits a clause that changes cost or liability. **Recovery:** require clause-level citations for anything decision-bearing and have a human read those clauses; for contract renewal extraction, re-check contract folder against the source before re-running.
- **Failure:** An extracted date is the signature date, not the renewal/notice date the register needs. **Recovery:** define each field precisely, quote the clause it came from, and flag ambiguous clauses instead of guessing; here that means pausing contract renewal extraction and confirming contract folder with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: renewal register with pointers.
- [ ] Inputs actually used were the ones named (contract folder; extraction fields; register format) — nothing extra was pulled in.
- [ ] Check three extracted fields against the quoted clauses in the originals (for contract renewal extraction, against contract folder).
- [ ] Confirm action-by dates include notice and preparation time (for contract renewal extraction, against contract folder).
- [ ] Boundary held: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
- [ ] Uncertain, skipped or guessed items in contract renewal extraction are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Contracts and regulated documents stay in their restricted home; extracts shared onwards are minimised and redacted — in contract renewal extraction this protects renewal register with pointers.
- This is document handling and tracking, not legal advice; signing, terminating or disputing stays with qualified humans.
- Deadline systems have a human owner and a backup reminder outside the agent.
- Skill-specific boundary for contract renewal extraction: stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.

## Capability grounding and NOT VERIFIED

This skill relies on whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case, as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: enterprise SSO/RBAC/SOC 2 claims, retention periods and subprocessors were NOT VERIFIED in this pass. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Simular Sai
- [Simular Sai overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
