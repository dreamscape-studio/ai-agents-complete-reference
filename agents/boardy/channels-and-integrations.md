# Boardy — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boardy or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.


## Channels (officially documented, checked 2026-12-25)

| Channel | Documented use | Notes |
|---|---|---|
| Text / SMS | Message Boardy; reply STOP to stop texts | FAQ start path |
| WhatsApp | Message Boardy; phone number shared with a match when an open WhatsApp thread exists | Terms |
| Email | boardy@boardy.ai for asks and AI-assistant briefs; CC for scheduling | Homepage + FAQ |
| LinkedIn | You provide your profile URL; public profile used to describe you to matches; terms mention messaging the company page as an initial-contact route | Current availability of LinkedIn messaging: NOT VERIFIED beyond terms text |
| Phone / video call | Optional intake conversation; you bear carrier charges | Terms |
| Google Calendar | Connect for free/busy and Boardy-booked events | Privacy policy scopes below |
| Google Meet / Zoom / Microsoft Teams | Invite Boardy to listen, answer when asked, follow up | Homepage |
| ChatGPT / Claude | Draft an approved email brief to Boardy | Homepage |

Other channels sometimes mentioned in third-party coverage (for example X or iMessage variants) are NOT VERIFIED here unless listed above; check the official site for the current entry points.

## Google Calendar scopes (privacy policy)

- openid, userinfo.email, userinfo.profile — identify the connected account
- calendar.calendarlist.readonly — find primary calendar and timezone
- calendar.freebusy — busy blocks only, no titles/attendees
- calendar.events.owned — view owned-calendar event details for scheduling/prep/follow-up; write only for meetings Boardy books or is explicitly asked to manage

Boardy states it never requests contacts, Gmail, or Drive access, does not use Google data for advertising, and does not market to calendar attendees. You can disconnect in account settings or revoke at myaccount.google.com/permissions; already-processed calendar data may be retained unless deletion is requested.

## Integration etiquette

1. **CC scheduling:** only CC Boardy on threads where every recipient is fine with an AI scheduler reading the thread.
2. **Meeting guest:** announce Boardy in the invite, state its role, and offer a no-AI alternative. Never record or transcribe people by surprise.
3. **AI-assistant brief:** approve the exact text; remove confidential figures, customer names, and anything you would not want repeated to a match.
4. **Channel choice controls contact sharing:** email thread leads to email sharing, WhatsApp thread to phone sharing after double opt-in — pick deliberately.
