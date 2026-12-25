---
name: pwa-service-worker-strategy
description: "Use when: PWA caching serves stale app or breaks offline."
license: MIT
---

# PWA Service Worker Strategy

Category: frontend

## When to use

PWA caching serves stale app or breaks offline. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Asset types
- Api caching needs
- Update ux

## Steps

1. Precache app shell with Workbox generateSW or injectManifest.
2. Runtime-cache APIs stale-while-revalidate only for safe GETs.
3. Version caches and delete old on activate event.
4. Show update prompt on waiting worker instead of silent reload.
5. Test offline with DevTools and real device airplane mode.
6. Never cache authenticated responses in shared caches.

## Outputs

- Offline-capable PWA with controlled updates.

## Limits and pitfalls

- Service worker bugs persist across deploys; test update path.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
