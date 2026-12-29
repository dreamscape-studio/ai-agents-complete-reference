---
name: calendar-ui-design
description: "Use when designing month, week, and agenda calendar views."
license: MIT
---

# Calendar UI Design

## When to use

Scheduling, booking, or events need a calendar interface.

## Inputs

- View types needed
- Event density
- Booking or read-only
- Time zones involved

## Steps

1. Choose default view by task: month for overview, agenda for action
2. Design event chips with time, title, and colour coding rules
3. Handle overlapping and all-day events explicitly
4. Show time zone where it matters
5. Design empty days and today indicator clearly

## Output

Calendar view designs with event and state rules.

## Quality checks

- Overlaps remain readable
- Time zone is never ambiguous
- Today and selected day are distinct

## Limits

- Date and time logic needs developer testing across time zones
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
