# Doti — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | **Channels and integrations** | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti, HeyDoti, or Wordbricks, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Channels

| Channel | Documented status (2026-12-25) |
|---|---|
| iMessage | Primary channel on iPhone |
| RCS | Primary channel on iPhone and Android |
| LINE | Channel/service named Doti in terms and privacy policy |
| iOS app | Optional, free, existing account required, iOS 18+ |
| Web dashboard | For connecting accounts and changing settings |
| SMS/MMS | Phone verification and service messages; message/data rates may apply |

Android has no documented native app; Android use is over RCS. A native Android
app is NOT VERIFIED. Group conversations on any channel are NOT VERIFIED.

## Integrations named in official sources

Homepage: Gmail, Google Calendar, Google Drive, Slack, "and more".
Privacy policy, depending on availability and permissions you grant: Google Docs,
Sheets, Slides, and Tasks; Microsoft Outlook and other Microsoft services; Yahoo
mail/contacts; GitHub; Linear; Granola; LINE; plus generic email, calendar,
productivity, communication, developer, and file services.

Treat the privacy-policy list as "may be available", not a guarantee for your
account. Confirm each connection in the dashboard before relying on it.

## What connecting exposes

- Email: bodies, subjects, attachments, sender/recipient, labels, filters,
  contacts, and history, per the privacy policy.
- Calendar: titles, descriptions, times, recurrence, attendees, locations,
  meeting links, and invitations.
- Drive/Docs/Sheets/Slides: names, metadata, contents, sharing settings; Doti may
  read, create, modify, move, share, or trash files at your direction, including
  files others shared with you.
- Browser sessions: page content, cookies/session state, form contents,
  screenshots, and downloads; persistent browser profiles may keep sites signed in.

## Connection discipline

1. Connect one service at a time, starting with the least sensitive.
2. Prefer read-and-draft patterns (triage, drafts) before send-on-my-behalf.
3. Review sharing settings on Drive before connecting; Doti inherits your access.
4. Disconnect anything you stop using; disconnecting stops new access but does
   not by itself delete data already stored (request deletion separately).
5. Keep a written inventory of connections and review it monthly
   (see [worksheets](worksheets/README.md)).
