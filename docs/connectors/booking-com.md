# Booking.com — connector guide

> Unofficial community guide. Availability, exact features and permission
> scopes vary by plan, region, account type and the service's own rules.
> This page describes, in general terms, what connecting a service like
> Booking.com typically enables; it is not a promise that every action below is
> available in every account. Where this page and official documentation
> conflict, the official source wins.

**Category:** Travel stays

## What connecting enables

Connecting Booking.com generally lets an agent search hotels and stays, compare rates and cancellation terms, prepare bookings for approval, using your real
account data instead of guesses. Reading and summarising are the safest
starting point; actions that change data, notify people, publish content or
move money should stay behind explicit approval until you trust the setup.

## Typical tasks

- Compare refundable vs non-refundable rates.
- Check breakfast, parking and late check-in.
- Shortlist by distance to a venue.

## Setup and approval notes (general)

- If the service offers an official connector, connect through its official sign-in or authorisation flow for Booking.com; if it does not, do not use unofficial credential-sharing workarounds;
  never paste passwords, secret keys or one-time codes into chat.
- Screenshot or save the rate conditions you relied on.
- Grant the narrowest access that covers your use case (read-only first
  where that is an option), and review connected access periodically.
- Decide in advance which actions always need your approval — a good
  default is: sending, publishing, deleting, sharing, booking and paying.
- Verify which account is connected before relying on its data, especially
  if you have personal, work and family accounts with similar names.

## Limits and privacy

- Prices and availability change quickly.
- Free cancellation deadlines matter.
- Booking needs approval.
- The service's own terms, rate limits and regional rules still apply;
  a connector does not remove them.
- Data read from Booking.com should be shared onward only where the task
  requires it, and never published without your approval.
- If results look wrong, check the connected account, date range and
  filters before assuming data is missing.

## Example requests

- "Find hotels near the conference with free cancellation and breakfast."
- "Compare total prices for three nights including taxes."

## Good habits

1. Start with a read-only request and check the answer against Booking.com
   itself.
2. Name the account, date range and exact items you mean.
3. Ask for a draft or preview before any send, publish, share or payment.
4. Keep a short list of what the connection may do without asking, and
   revisit it when your use changes.

See also: [Connectors overview](../04-connectors.md) ·
[Limits and safety](../06-limits-and-safety.md) ·
[All connector guides](README.md)

Guide checked 2026-12-29 against the general documented shape of this service category; it was not individually verified against this service's current official documentation. Some services do offer official agent connectors and some do not: availability for this specific service is NOT VERIFIED here, so confirm on the service's official docs before relying on it. Product names belong to their makers, no affiliation is implied, and this guide is MIT-licensed original text.
