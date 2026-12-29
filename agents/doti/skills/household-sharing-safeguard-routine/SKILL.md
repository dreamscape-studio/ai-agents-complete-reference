---
name: doti-household-sharing-safeguard-routine
description: "Household Shared Rules: Safeguard Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Household Shared Rules: Safeguard Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for safeguard routine work centred on household shared rules. Documented basis: individual consumers only; household use needs explicit rules. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Who may ask Doti for what
- Shared calendar and list conventions
- Private topics excluded from shared context
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Write household rules before the second person relies on it
2. Keep one canonical calendar and list
3. Review conflicts weekly

## Guardrails specific to this skill
- Design against: Two people issuing conflicting instructions to one agent.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Actions affecting the household wait for the named approver. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Household rule note both parties agreed to. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Two people issuing conflicting instructions to one agent.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Organise this: safeguard routine work centred on household shared rules. Batch it into one list with dates and owners, remind me at Friday 23 July at 11:00, and ask before ordering, booking, or messaging anyone about it."

**Run.** For safeguard routine work centred on household shared rules, Doti works the skill in order: (1) Write household rules before the second person relies on it; (2) Keep one canonical calendar and list; (3) Review conflicts weekly. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back one dated list with each item's owner, next action, and the reminder that will fire, tied to this job (safeguard routine work centred on household shared rules), plus a plain statement of anything still open. That matches this skill's evidence bar: Household rule note both parties agreed to. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **Two people issuing conflicting instructions to one agent — the named risk for household shared rules: safeguard routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Reminders multiply until they are ignored, including the one that mattered.** Recovery: Cap reminder volume, merge duplicates, and review after a week which reminders actually changed behaviour.
- **A shared/published item exposes more than intended because its visibility setting was never checked.** Recovery: Check private-versus-published before sharing any link, and re-check after edits; public listings may go through safety checks but visibility is your control.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in household shared rules: safeguard routine, that means 'safeguard routine work centred on household shared rules' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm owners accepted their items; an unowned list item is a future miss.
- [ ] Walk the list against reality once: dates, owners, and supplies physically present.
- [ ] Evidence for household shared rules: safeguard routine is present and checked at the source: Household rule note both parties agreed to.
- [ ] Inputs for household shared rules: safeguard routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in household shared rules: safeguard routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Ordering, booking services, or giving a home address/access details to a third party waits for your explicit yes.
- Pet/plant care instructions given to others are written down exactly, including medication or feeding limits, not paraphrased.
- Insurance, warranty, and serial-number records stay in your own files, not only in chat history.
- Doti-specific, applied to household shared rules: safeguard routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Passwords, codes, IDs, and other people's private details do not belong in memory, stories, or shared items.

## Capability grounding

For household shared rules: safeguard routine (safeguard routine work centred on household shared rules), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
