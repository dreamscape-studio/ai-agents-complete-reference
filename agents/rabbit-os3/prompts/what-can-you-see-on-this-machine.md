# rabbit OS3 — What Can You See on This Machine

> Unofficial community reference, checked 2026-12-25. Not affiliated with rabbit OS3 or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: a cloud-coordinated agent across web, desktop, messaging and optional r1 hardware; a local rabbit agent on connected Windows, macOS and Linux computers working with files, apps and terminal; persistent memory and skills; image understanding and editing; small native r1 programs previewed in r1 studio; and phone calls to standard US/Canada numbers up to 15 minutes. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Ask OS3 to report exactly what it can access on a named machine.

## Inputs to provide

- machine name
- scope questions
- output format

## Copy-ready prompt

```text
Help me with: what can you see on this machine. Ask OS3 to report exactly what it can access on a named machine
Inputs: machine name, scope questions, output format.
Work in this order: (1) list folders, apps and terminal access in scope. (2) name anything broad or full-access. (3) compare against my register. (4) recommend narrowing.
Stop and ask me before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call.
Report back with: access report per machine. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. List folders, apps and terminal access in scope.
2. Name anything broad or full-access.
3. Compare against my register.
4. Recommend narrowing.

## Approval gate

Stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Access report per machine. Check it against the source system, not only against rabbit OS3's own summary, and keep a copy outside rabbit OS3 so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Hybrid cloud design: chats, memory and task content pass through rabbit and the model provider even when execution is local.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for rabbit OS3
- [rabbit OS3 overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
