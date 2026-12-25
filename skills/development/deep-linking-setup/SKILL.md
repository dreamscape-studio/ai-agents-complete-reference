---
name: deep-linking-setup
description: "Use when: Links from web/notifications must open exact app screens."
license: MIT
---

# Deep Linking Setup

## When to use

Links from web/notifications must open exact app screens.

## Inputs

Route map; platforms; fallback web pages.

## Steps

1. Define URL scheme and universal/app links per platform
2. Map each link type to screen plus parameters
3. Handle logged-out and missing-content destinations
4. Verify domain association files for app links
5. Test links from email, chat, and QR entry points

## Output

Working deep links with fallbacks.

## Quality checks

- All entry points tested
- logged-out path sensible
- association verified

## Limits

Deep link to a generic home screen wastes the intent.
