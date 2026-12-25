---
name: chrome-extension-manifest-v3
description: "Use when: Chrome extension migration to Manifest V3."
license: MIT
---

# Chrome Extension Manifest V3

Category: platforms

## When to use

Chrome extension migration to Manifest V3. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Background scripts
- Apis used
- Permissions

## Steps

1. Replace background page with service worker event-driven design.
2. Move state to chrome.storage; workers terminate when idle.
3. DeclarativeNetRequest instead of blocking webRequest.
4. Host permissions optional and requested at runtime.
5. Offscreen documents for DOM-dependent tasks.
6. Test service worker restart mid-operation.

## Outputs

- MV3 extension passing store review.

## Limits and pitfalls

- Persistent background assumptions break under MV3 lifecycle.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
