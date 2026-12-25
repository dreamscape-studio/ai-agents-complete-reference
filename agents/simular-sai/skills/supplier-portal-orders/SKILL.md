---
name: supplier-portal-orders
description: Prepare orders in a no-API supplier portal up to the pay step. Use with Simular Sai when this work recurs across apps or has no API.
---

# Supplier portal order prep

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Prepare orders in a no-API supplier portal up to the pay step.

## Machine and trust zone
Run it on a cloud Linux computer if every app in the chain has a Linux/browser path, otherwise cloud Windows — decide from the app list, not habit. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Build the basket from the approved order list.
2. Verify SKUs, quantities and prices against the list.
3. Screenshot the basket total.
4. Stop before checkout/payment for approval.
5. Record any unavailable item with its substitute suggestion.

## Approval boundary
Anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Evidence and review
Every changed record appears in a change list (before, after, source) attached to the task. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a supplier order that must go out before a price rise takes effect on Monday. The job: Prepare orders in a no-API supplier portal up to the pay step.

- **Input — Source named in the skill instructions:** "Build the basket from the approved order list" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — build the basket from the approved order list; then verify SKUs, quantities and prices against the list; then screenshot the basket total. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): every changed record appears in a change list (before, after, source) attached to the task. In this scenario that arrives as a reconciliation between systems with every difference explained by name, dated and checkable against the source in under a minute.

Boundary in play: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Build the basket from the approved order list" goes wrong in that the commitment step goes ahead on stale terms — price, availability or approval has moved since the brief. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of supplier portal order prep.
- **Failure:** Stock or listing data is updated in one system but not the other, so the same item sells twice. **Recovery:** name the system of record, update it first, and reconcile counts across systems after the run; for supplier portal order prep, re-check source named in the skill instructions against the source before re-running.
- **Failure:** A listing edit introduces a wrong price, variant or claim that customers then rely on. **Recovery:** preview listing changes as a diff and approve price/claim changes explicitly before publishing; in supplier portal order prep specifically, compare the result with the evidence expected (every changed record appears in a change list (before, after, source) attached to the task) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: every changed record appears in a change list (before, after, source) attached to the task.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Open one changed listing/order as a customer would see it (for supplier portal order prep, against source named in the skill instructions).
- [ ] Confirm exception items are queued with evidence, not silently closed (for supplier portal order prep, against source named in the skill instructions).
- [ ] Boundary held: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.
- [ ] Uncertain, skipped or guessed items in supplier portal order prep are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Customer personal data from orders stays in the order system; it is not copied into chats or spreadsheets unnecessarily — in supplier portal order prep this protects every changed record appears in a change list (before, after, source) attached to the task.
- Supplier bank-detail changes are treated as a fraud signal until verified through a known channel.
- Orders, payments and published listing changes are approval-gated with totals and destinations shown.
- Skill-specific boundary for supplier portal order prep: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram.

## Capability grounding and NOT VERIFIED

Documented basis: the developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): never put passwords, API keys or one-time codes in prompts, Skills or Library files; sign-in steps belong behind approval.

NOT VERIFIED: which plans include own-API-key, open-weight or on-prem model options is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
