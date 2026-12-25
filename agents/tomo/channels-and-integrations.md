# Tomo — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Tomo or Mapo Labs, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Channels
| Channel | Status |
|---|---|
| iMessage / text thread | Documented core interface |
| SMS | Documented in terms/privacy: replies, reminders, check-ins, login/account notices, support, occasional promotions; reply STOP to opt out, START to opt back in, HELP for help |
| Companion iOS app | Documented; App Store listing requires iOS 18.0 or later (iPhone), iPadOS 18.0 or later, visionOS 2.0 or later; English; age rating 13+ |
| Web dashboard / login | Reported in secondary sources (sign-in by phone number); exact scope NOT VERIFIED |
| Android app | NOT VERIFIED; none found in official sources read |
| WhatsApp / Telegram / Slack | NOT VERIFIED; none documented in official sources read |

## Integrations
| Integration | Documented use | Control |
|---|---|---|
| Google Calendar | Busy-time checks for group scheduling; create/update group events; only busy times shared with group | Disconnect or leave group; revoke via Google Account permissions |
| Gmail / Google Drive | Google Workspace APIs used solely for user-requested features; not used to train generalised AI/ML models | Revoke via Google Account permissions |
| Notion | Named connection in launch material; depth NOT VERIFIED | Third-party terms apply |
| Airtable | Named in terms as third-party platform; depth NOT VERIFIED | Third-party terms apply |
| Apple Health / HealthKit | Authorised categories only; coaching, insights, proactive reminders; not sold, not for advertising, not for generalised model training | Disconnect in app settings or revoke in Apple Health/device settings |
| YouTube (creator program) | Keyword replies and comment filtering for connected channels | Disconnect at the creator page; revoke via Google security settings |

## Group chat mechanics (documented)
- Adding Tomo or asking it to start a group makes terms/privacy apply to participants, including people without an account.
- Tomo receives every message and attachment, plus names, phone numbers/handles, and membership changes.
- Group memories may be used in participants' private conversations; a limited general private profile may appear in groups, designed to exclude sensitive information, with no guarantee against mistakes.
- Connections between participants are recorded and may be shown with names/profile pictures.
