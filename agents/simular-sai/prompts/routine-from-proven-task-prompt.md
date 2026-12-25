# Simular Sai — Routine from Proven Task Prompt

> Unofficial community reference, checked 2026-12-25. Not affiliated with Simular Sai or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: GUI computer-use on a dedicated Windows or Linux cloud computer or your own Mac/Windows device (BYOD); a task card approved before work starts; live VM View; approvals collected in the Sai Needs You queue and answerable by iMessage, SMS or Telegram; scheduled routines; reusable team-shareable Skills and one-click Tools under Abilities; a Library of uploads and outputs; and a developer surface of Sai API, Python/TypeScript SDKs and the @simular-ai/sai-mcp MCP server. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Turn a proven one-off task into a scheduled routine with guardrails.

## Inputs to provide

- proven task history
- cadence
- approval rules
- expiry

## Copy-ready prompt

```text
Help me with: routine from proven task prompt. Turn a proven one-off task into a scheduled routine with guardrails
Inputs: proven task history, cadence, approval rules, expiry.
Work in this order: (1) restate the task as a routine brief with machine and scope. (2) set cadence, expiry and failure reporting. (3) keep consequential steps approval-gated. (4) schedule only after my approval.
Stop and ask me before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account.
Report back with: routine definition. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Restate the task as a routine brief with machine and scope.
2. Set cadence, expiry and failure reporting.
3. Keep consequential steps approval-gated.
4. Schedule only after my approval.

## Approval gate

Stop and get an explicit yes from the user before sending, paying, publishing, deleting, signing in, or approving a task card that touches a real account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Routine definition. Check it against the source system, not only against Simular Sai's own summary, and keep a copy outside Simular Sai so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- BYOD runs need the Sai Agent installed and running and the machine awake; sleep interrupts work mid-task. No macOS cloud computer is documented.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for Simular Sai
- [Simular Sai overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
