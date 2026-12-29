---
name: doti-disconnect-and-delete
description: "Disconnect and Delete with Doti, the texting AI assistant. Use when: You are leaving Doti or removing a sensitive connection."
---

# Disconnect and Delete (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You are leaving Doti or removing a sensitive connection.

## Steps
1. Disconnect each account in the dashboard and revoke at the provider too (for example Google).
2. Request deletion of stored data via account controls or privacy@heydoti.co.
3. Ask for written confirmation of what was deleted and what is retained, and why.
4. Remove Vault entries and cancel routines before closing the account.

## Guardrail
Exit is a process, not a button. Get confirmation in writing.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Audit this with me: you are leaving Doti or removing a sensitive connection. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by Wednesday 06 January at 14:30. Change nothing until I say so."

**Run.** For you are leaving Doti or removing a sensitive connection, Doti works the skill in order: (1) Disconnect each account in the dashboard and revoke at the provider too (for example Google); (2) Request deletion of stored data via account controls or privacy@heydoti.co; (3) Ask for written confirmation of what was deleted and what is retained, and why; (4) Remove Vault entries and cancel routines before closing the account. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (you are leaving Doti or removing a sensitive connection), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Exit is a process, not a button. Get confirmation in writing — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Deletion is assumed complete when only the app connection was removed, while retained data or backups persist.** Recovery: Separate disconnect, data deletion, and account deletion; request each explicitly and keep written confirmation with dates.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in disconnect and delete (doti), that means 'you are leaving Doti or removing a sensitive connection' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm a revoked connection really fails on a low-stakes test, not just in the settings list.
- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] Evidence for disconnect and delete (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Disconnect each account in the dashboard and revoke at the provider too (for example Google).
- [ ] The approval gate held: nothing in disconnect and delete (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Provider app registrations made in your name are inventoried like accounts, with owners and revoke paths.
- Least privilege is the default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Doti-specific, applied to disconnect and delete (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.

## Capability grounding

For disconnect and delete (doti) (you are leaving Doti or removing a sensitive connection), this skill rests on documented Doti capability: a web dashboard for connecting accounts and settings, and a Vault where logins are designed to be used without Doti reading them; persistent browser sessions may keep sites signed in (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
