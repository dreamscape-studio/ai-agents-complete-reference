---
name: rails-hotwire-turbo-streams
description: "Use when: Rails app needs realtime updates without SPA complexity."
license: MIT
---

# Rails Hotwire Turbo Streams

Category: backend

## When to use

Rails app needs realtime updates without SPA complexity. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Pages needing live updates
- Action cable setup

## Steps

1. Broadcast Turbo Streams from model commits or jobs.
2. Use turbo_frame_tag for partial page updates without JS.
3. Target stream actions append/replace/remove with stable dom_ids.
4. Authorise stream subscriptions per user channel.
5. Fallback to polling meta refresh where websockets blocked.
6. Test broadcasts with assert_broadcast_on.

## Outputs

- Realtime Rails UI with server-rendered HTML.

## Limits and pitfalls

- Broadcasting from callbacks inside transactions sends rolled-back data.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
