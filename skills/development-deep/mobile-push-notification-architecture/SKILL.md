---
name: mobile-push-notification-architecture
description: "Use when: Push notifications unreliable across iOS and Android."
license: MIT
---

# Mobile Push Notification Architecture

Category: mobile

## When to use

Push notifications unreliable across iOS and Android. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Providers fcm/apns
- Token lifecycle
- Payload needs

## Steps

1. Register tokens server-side with user and device metadata.
2. Handle token refresh and prune invalid tokens on send errors.
3. Use data messages for silent sync, notification for display.
4. Deep link payloads validated against route allowlist.
5. Respect provisional authorisation and notification categories on iOS.
6. Test on real devices; simulators hide APNs behaviour.

## Outputs

- Reliable push pipeline with token hygiene.

## Limits and pitfalls

- Push is best-effort; never sole channel for critical alerts.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
