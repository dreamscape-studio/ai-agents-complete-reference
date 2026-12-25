---
name: mcp-tool-boundaries
description: "Mcp Tool Boundaries skill."
---

# Poke — MCP Tool Boundaries

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Set boundaries for MCP-connected tools: which tools, which actions, which approvals.

## When to use it

Use this skill when: set boundaries for MCP-connected tools: which tools, which actions, which approvals.

## Inputs to give Poke

Tools connected, allowed actions, banned actions

## Method

1. List tools and their write powers.
2. Ban destructive actions by name.
3. Require approval for any external send.
4. Log tool use in the weekly summary.

## Guardrail

MCP use is documented for Poke; per-tool safety behaviour is NOT VERIFIED.

## Done when

Tool power with explicit fences.

## Copy-ready starter

```text
Help me with: mcp tool boundaries. Inputs: Tools connected, allowed actions, banned actions. Ask me before spending, sending, or booking anything. Report back with: tool power with explicit fences.
```

## Worked example

Illustrative scenario (invented details): moving a project archive between two machines without losing or silently altering anything. The job: Set boundaries for MCP-connected tools: which tools, which actions, which approvals.

- **Input — Tools connected:** the current, dated version from Alder & Co., not last month's copy.
- **Input — Allowed actions:** alert only, no draft or booking, until the first week proves precision.
- **Input — Banned actions:** alert only, no draft or booking, until the first week proves precision (for banned actions specifically, re-checked at run time).

Run: Poke works the method in order — list tools and their write powers; then ban destructive actions by name; then require approval for any external send. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): tool power with explicit fences. In this scenario that arrives as a manifest of files touched, checksums/counts, and anything skipped with its reason, dated and checkable against the source in under a minute.

Boundary in play: mCP use is documented for Poke; per-tool safety behaviour is NOT VERIFIED. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "List tools and their write powers" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of mcp tool boundaries.
- **Failure:** Work happens on the only copy, so a bad edit cannot be undone. **Recovery:** snapshot or copy first, work on the copy, and keep the original until the result is verified; here that means pausing mcp tool boundaries and confirming tools connected with the owner before continuing.
- **Failure:** A conversion or extraction quietly drops tables, footnotes, annotations or embedded images. **Recovery:** check the output against a fidelity list — page count, tables, images — on a sample before running the batch; here that means pausing mcp tool boundaries and confirming tools connected with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: tool power with explicit fences.
- [ ] Inputs actually used were the ones named (Tools connected; allowed actions; banned actions) — nothing extra was pulled in.
- [ ] Compare counts before and after (files in, files out) and reconcile any difference by name (for mcp tool boundaries, against tools connected).
- [ ] Open a sample of outputs and check content, not just filenames (for mcp tool boundaries, against tools connected).
- [ ] Boundary held: mCP use is documented for Poke; per-tool safety behaviour is NOT VERIFIED.
- [ ] Uncertain, skipped or guessed items in mcp tool boundaries are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Secrets, credentials and personal documents are excluded from shared folders and from anything sent for summarisation — in mcp tool boundaries this protects tool power with explicit fences.
- Deletion and overwrite are approval-gated with the exact list shown; a preview table comes before any batch change.
- Originals are preserved until the transformed copy is verified; 'cleaned up' never means 'only copy destroyed'.
- Skill-specific boundary for mcp tool boundaries: mCP use is documented for Poke; per-tool safety behaviour is NOT VERIFIED.

## Capability grounding and NOT VERIFIED

This skill relies on custom integrations/automations through Poke Kitchen / Recipes, with MCP use documented, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.
