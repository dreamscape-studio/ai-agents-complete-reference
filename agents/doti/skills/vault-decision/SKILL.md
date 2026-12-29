---
name: doti-vault-decision
description: "Vault Decision with Doti, the texting AI assistant. Use when: You are deciding whether to store a login or card in the Vault."
---

# Vault Decision (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You are deciding whether to store a login or card in the Vault.

## Steps
1. Ask what the task needs: one-time sign-in or recurring access.
2. Prefer OAuth connections over stored passwords where offered.
3. Store only credentials for sites you truly delegate; review the list monthly.
4. Remember the documented design: usable by Doti, not readable, outside model context.

## Guardrail
Convenience compounds risk. Every stored credential is a standing authorization.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Audit this with me: you are deciding whether to store a login or card in the Vault. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by Saturday 03 July evening. Change nothing until I say so."

**Run.** For you are deciding whether to store a login or card in the Vault, Doti works the skill in order: (1) Ask what the task needs: one-time sign-in or recurring access; (2) Prefer OAuth connections over stored passwords where offered; (3) Store only credentials for sites you truly delegate; review the list monthly; (4) Remember the documented design: usable by Doti, not readable, outside model context. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (you are deciding whether to store a login or card in the Vault), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Convenience compounds risk. Every stored credential is a standing authorization — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Scope creep: a connection granted for one task quietly holds write access to mail, files, or calendar it never needed.** Recovery: Review scopes against the task that justified them; downgrade to read-only or revoke, then re-test the task still works.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in vault decision (doti), that means 'you are deciding whether to store a login or card in the Vault' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] After any revoke/delete, confirm in writing what was removed, what is retained, and for how long.
- [ ] Evidence for vault decision (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Ask what the task needs: one-time sign-in or recurring access.
- [ ] The approval gate held: nothing in vault decision (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Provider app registrations made in your name are inventoried like accounts, with owners and revoke paths.
- Doti-specific, applied to vault decision (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For vault decision (doti) (you are deciding whether to store a login or card in the Vault), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
