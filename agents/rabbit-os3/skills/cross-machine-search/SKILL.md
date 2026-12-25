---
name: rabbit-os3-cross-machine-search
description: "Search for a file or phrase across connected machines and report where each copy lives. Use with rabbit OS3 when this exact situation recurs."
---

# rabbit OS3 — Cross Machine Search

> Unofficial community reference, checked 2026-12-25. Not affiliated with rabbit OS3 or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: a cloud-coordinated agent across web, desktop, messaging and optional r1 hardware; a local rabbit agent on connected Windows, macOS and Linux computers working with files, apps and terminal; persistent memory and skills; image understanding and editing; small native r1 programs previewed in r1 studio; and phone calls to standard US/Canada numbers up to 15 minutes. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Search for a file or phrase across connected machines and report where each copy lives.

## Inputs to provide

- search term
- machines in scope
- folder limits

## Steps

1. Search named folders per machine.
2. Report path, size and modified date per hit.
3. Flag divergent copies.
4. Copy or delete nothing without approval.

## Approval gate

Stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Search report by machine. Check it against the source system, not only against rabbit OS3's own summary, and keep a copy outside rabbit OS3 so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Phone calls are limited to standard US/Canada numbers, maximum 15 minutes per call; other destinations are NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a first week with a connected computer, where trust is being earned on low-stakes tasks. The job: Search for a file or phrase across connected machines and report where each copy lives.

- **Input — Search term:** 'Marina Dental' plus the two named competitors, public sources only.
- **Input — Machines in scope:** the r1 plus the studio desktop.
- **Input — Folder limits:** a ceiling of $120 including fees and top-ups.

Run: rabbit OS3 works the method in order — search named folders per machine; then report path, size and modified date per hit; then flag divergent copies. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): search report by machine. In this scenario that arrives as a short report naming machine, folder, commands/actions taken and what was left unchanged, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Copy or delete nothing without approval" goes wrong in that the destructive step catches items outside the intended set because the selection rule matched more than expected. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of cross machine search.
- **Failure:** Work runs on the wrong machine, mixing personal and work contexts. **Recovery:** name the machine in every brief and require the agent to state which machine it is acting on before it starts; in cross machine search specifically, compare the result with the evidence expected (search report by machine) and treat any mismatch as this failure.
- **Failure:** A proposed command deletes, overwrites, installs or changes permissions beyond what the task needs. **Recovery:** preview every command in plain text, approve read-only inspection first, and refuse destructive verbs on a first approval; in cross machine search specifically, compare the result with the evidence expected (search report by machine) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: search report by machine.
- [ ] Inputs actually used were the ones named (search term; machines in scope; folder limits) — nothing extra was pulled in.
- [ ] Check that no new permissions, installs or persistent access were left behind after the task (for cross machine search, against search term).
- [ ] Confirm the machine, folder and account touched match the brief (for cross machine search, against search term).
- [ ] Boundary held: stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call.
- [ ] Uncertain, skipped or guessed items in cross machine search are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Full-access modes are never the default; folder and app scope is the narrowest that lets the task run — in cross machine search this protects search report by machine.
- Chats, memory and task content may pass through the provider even when execution is local — keep regulated or secret material out unless that path is acceptable.
- Shared or family machines are excluded unless every user of that machine has agreed to the agent's presence.
- Skill-specific boundary for cross machine search: stop and get an explicit yes from the user before running a terminal command, deleting or overwriting files, sending or paying, widening a connected computer's access, or placing a phone call.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: least privilege — read-only before write, one machine/folder scope at a time, revoke what you stop using. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the hybrid cloud design means chats, memory and task content pass through rabbit/model providers even when execution is local. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for rabbit OS3
- [rabbit OS3 overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
