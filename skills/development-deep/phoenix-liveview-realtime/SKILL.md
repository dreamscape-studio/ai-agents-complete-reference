---
name: phoenix-liveview-realtime
description: "Use when: Phoenix LiveView realtime UI without custom JS."
license: MIT
---

# Phoenix Liveview Realtime

Category: backend

## When to use

Phoenix LiveView realtime UI without custom JS. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Elixir app
- Pubsub topics
- Forms

## Steps

1. Mount with connected? check to avoid double data loading.
2. Use streams for large lists instead of assigns collections.
3. Handle events server-side; JS hooks only for browser APIs.
4. Broadcast updates via PubSub and handle_info.
5. Form validation with changesets and phx-change debounce.
6. Test LiveView with Phoenix.LiveViewTest interactions.

## Outputs

- Realtime LiveView UI with stream efficiency.

## Limits and pitfalls

- LiveView state per user costs server memory; plan capacity.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
