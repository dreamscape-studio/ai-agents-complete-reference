---
name: caddy-email-appointment-into-calendar-event
description: Email appointment into calendar event with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Email appointment into calendar event

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## The problem

A dentist or school email holds the real date is exactly the scattered-information problem Caddy is documented to address: calendars and conversations turned into actionable items.

## Setup

Start in your private Caddy thread unless everyone affected is in the group. Have the email thread ready; connect a tool only if the task truly needs its data.

## Workflow

1. State the outcome in one sentence.
2. Add constraints and the approval gate.
3. Review an event with time, place and notes, listed back for checking.
4. Approve, edit, or stop — silence is not approval.

## Failure mode

Guard against timezone or AM/PM misread in the source email. Beta behaviour varies; verify the first few runs against the source.

## Done when

You can point to an event with time, place and notes, listed back for checking and confirm it matches the source material.
