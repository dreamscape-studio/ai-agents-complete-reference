# Goodreads — connector guide

> Unofficial community guide. Availability, exact features and permission
> scopes vary by plan, region, account type and the service's own rules.
> This page describes, in general terms, what connecting a service like
> Goodreads typically enables; it is not a promise that every action below is
> available in every account. Where this page and official documentation
> conflict, the official source wins.

**Category:** Books and reading

## What connecting enables

Connecting Goodreads generally lets an agent review shelves, ratings and reading progress and build recommendation or challenge plans from a connected account, using your real
account data instead of guesses. Reading and summarising are the safest
starting point; actions that change data, notify people, publish content or
move money should stay behind explicit approval until you trust the setup.

## Typical tasks

- Summarise books read this year by genre.
- Build a to-read shortlist for a holiday.
- Find the highest-rated unread books on a shelf.
- Plan a reading challenge pace.
- Draft a review from your notes.

## Setup and approval notes (general)

- If the service offers an official connector, connect through its official sign-in or authorisation flow for Goodreads; if it does not, do not use unofficial credential-sharing workarounds;
  never paste passwords, secret keys or one-time codes into chat.
- Confirm the account; shelves and reviews may be public depending on settings.
- Grant the narrowest access that covers your use case (read-only first
  where that is an option), and review connected access periodically.
- Decide in advance which actions always need your approval — a good
  default is: sending, publishing, deleting, sharing, booking and paying.
- Verify which account is connected before relying on its data, especially
  if you have personal, work and family accounts with similar names.

## Limits and privacy

- Recommendations reflect ratings data, not guaranteed taste.
- Public reviews and shelves affect your visible profile.
- Edition and page-count data can be inconsistent.
- The service's own terms, rate limits and regional rules still apply;
  a connector does not remove them.
- Data read from Goodreads should be shared onward only where the task
  requires it, and never published without your approval.
- If results look wrong, check the connected account, date range and
  filters before assuming data is missing.

## Example requests

- "What have I rated five stars this year?"
- "Pick three short novels from my to-read shelf."
- "How many pages a day to finish the challenge?"

## Good habits

1. Start with a read-only request and check the answer against
   Goodreads itself.
2. Name the account, date range and exact items you mean.
3. Ask for a draft or preview before any send, publish, share or payment.
4. Keep a short list of what the connection may do without asking, and
   revisit it when your use changes.

See also: [Connectors overview](../04-connectors.md) ·
[Limits and safety](../06-limits-and-safety.md) ·
[All connector guides](README.md)

Guide checked 2026-12-29 against the general documented shape of this service category; it was not individually verified against this service's current official documentation. Some services do offer official agent connectors and some do not: availability for this specific service is NOT VERIFIED here, so confirm on the service's official docs before relying on it. Product names belong to their makers, no affiliation is implied, and this guide is MIT-licensed original text.
