# Fyxer — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | **Channels and integrations** | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Fyxer or Fyxer AI Limited. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording, MIT licence; product names belong to their owners.


## Where you use it
| Surface | Documented use |
|---|---|
| Gmail / Outlook | Labels/folders in your existing inbox; reply drafts in your drafts |
| Fyxer hub / dashboard | Briefings, Spaces, follow-ups, settings, billing, chat |
| Slack | Ask @Fyxer; Flow results and client updates posted to channels |
| Microsoft Teams | Ask @Fyxer for briefings, catch-ups, handovers; Flow delivery |
| Email | Ask by email / reply; briefings and meeting summaries delivered by email |
| Zoom / Google Meet / Teams meetings | Notetaker joins, records, summarises |
| Browser | Listed among integrations on the pricing page; exact scope NOT VERIFIED |

## Integrations named officially
Gmail, Outlook (Microsoft 365/Exchange Online), Google Calendar, Outlook calendar, Slack, Microsoft Teams, Zoom, Google Meet, and HubSpot (meeting summaries, follow-ups, and decisions logged to the matching contact, deal, or company). Pricing table: MCP context in Claude, ChatGPT, and your own tools on Team and Enterprise; full API on Enterprise only. Salesforce and Asana availability is NOT VERIFIED from the official pages fetched for this check — confirm in the product before relying on them.

## Gmail versus Outlook behaviour
Help-centre guidance: in Gmail, labels behave like folders and Gmail filters can override Fyxer if they archive/skip first. In Outlook, folders and categories are parallel systems: a category tag does not move mail, while filing moves it under a matching folder; Outlook on the web is recommended for reliable sync, and classic Outlook can be less stable. If Keep my own labels is on, already-labelled mail is not sorted.

## Hard limits
- Shared/group inboxes are not supported: info@, sales@, support@, Microsoft 365 shared mailboxes, and Google Group inboxes. Fyxer connects to one person's inbox and calendar at a time; each teammate connects their own.
- Apple Mail is listed as not yet supported on Fyxer's information page.
- IMAP/POP3, on-premise/hybrid Exchange, and alias-only accounts: NOT VERIFIED from official pages fetched here; check the help centre before planning a rollout.
- Some Microsoft 365 tenants may need IT-admin approval before connecting: NOT VERIFIED in fetched official text, but plan for an admin-consent step in managed tenants.

## Team visibility boundary
Help-centre articles state Fyxer is private per user by default: teammates and even admins cannot read your inbox, drafts, categories, or meeting recordings unless you share them or they were invited. Shared visibility comes only from Spaces, shared follow-ups, and content you explicitly share; Viewer access is read-only and, on Team/Enterprise, admin-controlled, revocable, and logged.
