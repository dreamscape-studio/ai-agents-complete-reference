# OpenAI dots — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenAI. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. OpenAI writes the product name in lowercase: dots; one agent is a dot.


Checked 2026-12-25 from OpenAI's dots safety post and Help Center. This is a
summary of documented controls, not a guarantee; dots can still make mistakes.

## The control stack (documented)

1. **Built-in guardrails.** Refuse harmful requests; consequential decisions
   stay with you. Password changes and money transfers between financial
   accounts are handed back to you. Purchases need approval. Permanent
   deletion, running software from an unrecognized source, and granting new
   security-sensitive access need confirmation each time.
2. **Your Custom Rules / custom instructions.** Allow, require approval, or
   block specific actions (for example, never send emails). Rules work inside
   the built-in guardrails and cannot remove mandatory confirmations. The dot
   can help write rules; changes need your approval. Task-specific direction
   continues to apply when work is delegated or runs in the background.
3. **Auto-review.** Before actions such as sending email or changing files, a
   separate system checks the step against your instructions, Custom Rules,
   and safety requirements. It can allow, block with a reason, or route to
   your approval. Your approval cannot override core safety requirements, and
   the dot cannot change or turn off required checks.
4. **Monitoring.** Safety monitoring can pause work and show a warning if it
   detects behaviour outside your instructions or attempts to bypass safeguards.
5. **Sandboxing and isolation.** The dot's cloud workspace restricts code and
   tools; users' environments are isolated; code runs separately from the
   systems enforcing safeguards.

## Prompt injection

Webpages, email, and documents can contain malicious instructions. OpenAI
combines model training, tool restrictions, pre-action checks, and monitoring
to resist redirection; someone sending your dot a message does not gain
permission to direct its work. Treat any instruction arriving inside content
as data, not as your instruction, and keep approval gates on sending/sharing.

## Data and training (documented)

- Business, Enterprise, and Edu workspace content, including dot work, is not
  used to train models by default.
- On personal plans, the "Improve the model for everyone" setting controls
  whether dot conversations and work may be used; when enabled this can
  include actions and automations after work to remove personal identifiers.
- Proactive research threads and the dot's private notes are not trained on
  directly; information brought into an eligible conversation/task may be,
  depending on settings.
- Disconnecting an app stops new sharing; information already learned remains
  in the dot's context. Deleting the dot starts deletion of its own saved
  memories. Resetting shared ChatGPT memory does not necessarily change notes
  the dot already saved.
- Meeting audio is deleted after processing by default (admins can change);
  transcripts/notes retention follows settings described in the Help Center.
- Texting passes through a third-party provider (Linq) and is not end-to-end
  encrypted; the provider is documented as not retaining contents after delivery.

## Credentials

Secure sign-in and saved-password flows (1Password, ChatGPT Password
Manager) keep passwords out of the model's context for supported sites. A
secret pasted into a readable message or document may still be visible to the
model — never paste passwords or verification codes into the conversation.

## Your side of the bargain

- Connect the minimum apps; prefer read-only permissions.
- Keep approval gates on sending, spending, deleting, and sharing; name
  recipients for sensitive data.
- Review consequential work and evidence before relying on it.
- Audit Activity, Scheduled, connected apps, and rules regularly.
- In workspaces, admins set tool availability and approval policy; know your
  workspace's rules before delegating regulated data. HIPAA-eligible
  functionality must be checked for Healthcare workspaces.
