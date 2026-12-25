# Doti — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti, HeyDoti, or Wordbricks, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

Summarized in original wording from the official privacy policy (updated
2026-09-30) and terms (updated 2026-09-19), checked 2026-12-25. Read the
originals before connecting accounts; they govern.

## Trust boundary

- Doti runs in the cloud in a private workspace, never on your phone or computer.
- It acts on authorization you give: direct instructions, approvals, recurring
  instructions, configured rules, and connected-service permissions. Recurring
  authorization can keep producing actions without a fresh prompt each time.
- Not every action requires a separate confirmation. Doti may ask before
  higher-impact actions (purchases, payments, bookings, sending documents,
  submitting sensitive information), but do not rely on being asked: set your
  own approval rules in writing.
- AI can misunderstand instructions or infer context incorrectly. Sent messages,
  submitted forms, and processed transactions may be impossible to reverse.
  Cancelling a task does not undo a completed external action, and retries can
  duplicate one. Verify status before re-asking.

## Vault and credentials

- Logins stored in the Vault are designed to be used without Doti reading the
  password; credentials are handled outside the AI model context and are not
  used to train models. Payment-card details may also be stored in the Vault.
- Persistent browser sessions may keep websites signed in between tasks.
- You remain responsible for account security and for reporting unauthorized use.

## Data and training

- Personnel do not routinely browse private content; access is limited to
  support you request, security/abuse investigation, legal process, or
  aggregated/de-identified data.
- Third-party AI providers are contractually/configurationally restricted from
  training general-purpose models on Doti inputs/outputs, per the policy.
- Unless you opt out, eligible interactions may be used to train or improve
  Wordbricks' own AI systems. Opt out in-product where available or by contact.
- Google user data is excluded from training, advertising, and sale; disconnecting
  Google stops new access but does not itself delete stored data. Deletion can be
  requested via account controls or privacy@heydoti.co.
- Mobile numbers and messaging consent are not sold or shared for third-party
  marketing; providers such as Twilio process numbers only to operate messaging.
  Optional promotional SMS can be stopped with STOP; HELP where supported.

## Your hygiene

1. Connect least-sensitive accounts first; review Drive sharing before connecting.
2. Use the Vault instead of texting passwords; never text one-time codes.
3. Keep approval gates on send/book/buy/submit until trust is earned with evidence.
4. Opt out of training early if that is your preference; note the date.
5. On exit: disconnect everything, request deletion, and confirm in writing.

NOT VERIFIED: encryption specifics, data-residency, retention periods per data
type, SOC 2 or similar certifications, and breach-notification timelines were not
confirmed in the sources summarized here; ask privacy@heydoti.co.
