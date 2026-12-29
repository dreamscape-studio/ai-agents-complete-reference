---
name: appointment-booking-automation
description: "Use when offering online booking with availability, reminders, and rescheduling."
license: MIT
---

# Appointment Booking Automation

## When to use

Appointments are arranged by phone tag and messages.

## Inputs

- Services and durations
- Staff availability
- Buffer times
- Reminder preferences

## Steps

1. Publish real availability synced with calendars
2. Add buffers between appointments automatically
3. Send confirmation and reminder messages with reschedule links
4. Handle time zones explicitly for remote clients
5. Track no-shows and adjust reminder timing

## Output

Booking flow with buffers, reminders, and no-show tracking.

## Quality checks

- Double bookings impossible by design
- Reminders include reschedule option
- Time zones unambiguous

## Limits

- Client contact details need privacy-compliant handling
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
