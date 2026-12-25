# Maverick — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | **Channels and integrations** | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Maverick or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.


## Channels

### iMessage (official)
The official messages page says: text a number, no app to download and no account to make. Reporting adds that Maverick can be added to iMessage group chats to coordinate plans and settle dates. Your phone number or messaging identifier is received and used to create and recognise your account, deliver replies, reminders and follow-ups, and link your account if you later sign in on the web (official privacy policy). You can use Maverick through iMessage without giving an email address.

### Telegram (official)
The official messages page offers your own Maverick bot on Telegram, set up from the web app in a few taps, with a sign-in route for people who already have an account. Whether Telegram supports the same group-chat and approval behaviour as iMessage is NOT VERIFIED.

### Web app (official)
The privacy policy and terms reference a web application at app.usemaverick.io, used for sign-in, purchases and Telegram setup. Its full feature set is NOT VERIFIED.

### Not confirmed
WhatsApp appears in one secondary comparison table but not on the official messages page: NOT VERIFIED. SMS, RCS, Signal, Slack-as-channel and a native mobile app are likewise NOT VERIFIED. Discord, Slack and similar names in reporting refer to integrations, not necessarily chat channels.

## Integrations

- Reported claim: hundreds of integrations, including Discord, Gmail and Slack (TechCrunch, November 2026).
- Secondary directory list (28 named): Airtable, Asana, Discord, GitHub, GitLab, Gmail, Google Calendar, Google Chat, Google Docs, Google Drive, HubSpot CRM, Intercom, Jira, Linear, Microsoft Outlook, Notion, Apollo.io, PayPal, Pipedrive, QuickBooks Online, Salesforce, Shopify, Slack, Stripe, Vercel, WooCommerce, Xero, and more. Treat this as a lead to verify in-product, not as confirmed current availability.
- Officially described in the privacy policy: Google account sign-in plus authorised Gmail, Calendar, Drive, Docs, Sheets, Slides, Meet and Forms actions.
- Pro is reported to cap connected apps at 20, so the practical question is not how many exist but which 20 earn their place.

## Connecting apps safely

1. Connect one app at a time and test with a read-only request first ("summarise", "find", "list").
2. Grant the narrowest permissions offered; re-check after any reconnect prompt.
3. Before the first write action in each app, require an approval prompt showing the exact change.
4. Keep a written inventory of connected apps, scopes and dates; review it monthly.
5. Disconnect apps you no longer use; a connected app you forgot is standing access.
6. Never connect an app whose data you would not want summarised into a text thread.
