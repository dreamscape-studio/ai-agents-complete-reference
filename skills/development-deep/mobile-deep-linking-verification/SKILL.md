---
name: mobile-deep-linking-verification
description: "Use when: Deep links open app reliably and safely."
license: MIT
---

# Mobile Deep Linking Verification

Category: mobile

## When to use

Deep links open app reliably and safely. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Domains
- Routes
- Android app links
- Ios universal links

## Steps

1. Host apple-app-site-association and assetlinks.json correctly.
2. Verify with platform validators before release.
3. Parse and validate link parameters before navigation.
4. Handle deferred deep links after install separately.
5. Fallback to web content when app absent.
6. Test links from email, QR and other apps.

## Outputs

- Verified deep links with safe parameter handling.

## Limits and pitfalls

- Custom URL schemes are hijackable; prefer verified links.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
