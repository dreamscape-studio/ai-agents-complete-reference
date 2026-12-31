# Google Slides — connector guide

> Unofficial community guide. Availability, exact features and permission
> scopes vary by plan, region, account type and the service's own rules.
> This page describes, in general terms, what connecting a service like
> Google Slides typically enables; it is not a promise that every action below is
> available in every account. Where this page and official documentation
> conflict, the official source wins.

**Category:** Presentations

## What connecting enables

Connecting Google Slides generally lets an agent create and edit decks, slides, speaker notes and simple layouts, using your real
account data instead of guesses. Reading and summarising are the safest
starting point; actions that change data, notify people, publish content or
move money should stay behind explicit approval until you trust the setup.

## Typical tasks

- Build a deck from an outline or report.
- Shorten a deck to a five-minute version.
- Add speaker notes and a closing slide.
- Restyle titles and bullet density.
- Export slides as PDF or images.

## Setup and approval notes (general)

- If the service offers an official connector, connect through its official sign-in or authorisation flow for Google Slides; if it does not, do not use unofficial credential-sharing workarounds;
  never paste passwords, secret keys or one-time codes into chat.
- Provide a template or brand colours if visual consistency matters.
- Grant the narrowest access that covers your use case (read-only first
  where that is an option), and review connected access periodically.
- Decide in advance which actions always need your approval — a good
  default is: sending, publishing, deleting, sharing, booking and paying.
- Verify which account is connected before relying on its data, especially
  if you have personal, work and family accounts with similar names.

## Limits and privacy

- Design fidelity is limited compared with manual design tools.
- Images must be licensed for your use.
- Long decks need a human visual check.
- The service's own terms, rate limits and regional rules still apply;
  a connector does not remove them.
- Data read from Google Slides should be shared onward only where the task
  requires it, and never published without your approval.
- If results look wrong, check the connected account, date range and
  filters before assuming data is missing.

## Example requests

- "Turn this report into eight slides with speaker notes."
- "Make a title slide and agenda for the client review."
- "Cut this deck from 20 slides to 10 without losing the ask."

## Good habits

1. Start with a read-only request and check the answer against Google Slides
   itself.
2. Name the account, date range and exact items you mean.
3. Ask for a draft or preview before any send, publish, share or payment.
4. Keep a short list of what the connection may do without asking, and
   revisit it when your use changes.

See also: [Connectors overview](../04-connectors.md) ·
[Limits and safety](../06-limits-and-safety.md) ·
[All connector guides](README.md)

Guide checked 2026-12-29 against the general documented shape of this service category; it was not individually verified against this service's current official documentation. Some services do offer official agent connectors and some do not: availability for this specific service is NOT VERIFIED here, so confirm on the service's official docs before relying on it. Product names belong to their makers, no affiliation is implied, and this guide is MIT-licensed original text.
