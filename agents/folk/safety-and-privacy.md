# Folk — Safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

**Safety and privacy** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Folk, Nozomio Labs, or Nozomio, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. This section is original writing under the repository MIT licence; no vendor text is copied.


## Trust boundary in one paragraph

Folk is a hosted service, not software on your own machine. It sees the
messages you send it, conversations it is included in, and whatever connected
apps you authorise. The official FAQ says it cannot read your other texts, does
not use conversations to train models, and does not sell chats; service
providers run parts of the product, detailed in the privacy policy. Those are
vendor statements, not independent audit results; no SOC 2 report or
independent security audit was confirmed in sources checked (NOT VERIFIED).

## What the privacy policy describes (checked 2026-12-25)

- Hosted agent servers and, for some accounts, a dedicated cloud sandbox;
  account data isolated by user; temporary computers may run tasks.
- Account data: phone number, Telegram details if used, sign-in file, settings.
- Conversations: messages, photos, and files you send, plus replies; voice is
  transcribed; iPhone dictation may use Apple speech recognition under Apple's
  terms, with only the transcript reaching Folk.
- Billing: plan and invoices; Stripe for web checkout; Apple in-app purchases
  in the iPhone app, with a purchase-screen provider receiving purchase events.
  Payment details saved in a Folk vault, if you choose, are stored encrypted
  for purchases you authorise.
- Optional Plaid bank link: read-only balances/transactions, cannot move
  money, unlinking removes the synced copy.
- Connected apps: secure keys and permissions stored; disconnect revokes access
  immediately; previously saved emails/files/notes remain until deleted.
- Google read-only option: Folk can see but never send, edit, or delete.

## Approval discipline

- Default to draft-only for email, messages to other people, bookings, and
  purchases. Require a yes to the exact text/item and total cost.
- Treat group threads as public to the group. Crew-style coordination between
  friends' agents was reported in 2026 with approvals; current availability
  and privacy boundaries are NOT VERIFIED — test with trivia first.
- Characters share your one memory. Do not tell a character anything you would
  not want another character, or a shared story, to reference.
- Public character/skill listings go through safety checks per the FAQ, but
  you control private versus published; check before sharing a link.

## Sensitive-data rules

- Never paste passwords, one-time codes, full card numbers, or government IDs
  into a chat thread. Use official connect flows and vaults only if you choose.
- Health, money, and location context make check-ins smarter and breaches
  worse. Connect the minimum that produces value; prefer read-only.
- Folk is not a therapist and not professional advice (FAQ/terms). For crisis,
  medical, legal, or financial decisions, use qualified humans; let Folk
  organise notes and reminders around that help.

## Age and content boundaries

Terms: at least 13 to use Folk, parent/guardian permission under 18;
characters and the gallery are adults-only 18+. FAQ: character chats are never
explicit; romance, flirting, and dark stories are allowed within policy.
Birthday may be requested for character creation and is not guessed.

## Data controls to actually use

- Read, edit, and erase memory; tell a character to forget specific items.
- Disconnect apps in settings; unlink bank access; review permissions shown
  per connected account.
- Delete the account in iPhone app settings or web privacy settings; review
  the confirmation and any records the policy says must be kept.
- For human help, tell Folk you need a human or use the support email in the
  official FAQ, with what you were doing and roughly when it broke.

## Red flags

- Any site other than folk.com asking for Folk credentials or payment.
  folk.app is a different company's CRM.
- A character or listing asking you to move payment or secrets off-platform.
- Pricing that differs from your account purchase screen; historical Pro/Max
  reports conflict with current free + folk+ pages.
- Proactive messages outside your quiet hours after you asked to stop:
  pause routines, check channel settings, and contact support if it persists.
