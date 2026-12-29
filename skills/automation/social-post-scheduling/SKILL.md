---
name: social-post-scheduling
description: "Use when scheduling social media posts in batches with approval and timing rules."
license: MIT
---

# Social Post Scheduling

## When to use

Posting manually at peak times is impractical.

## Inputs

- Platforms and accounts
- Content calendar
- Approval process
- Best posting times from analytics

## Steps

1. Batch-create content by pillar and platform format
2. Schedule at times supported by audience analytics
3. Route posts through approval before they queue
4. Leave room to pause the queue during sensitive events
5. Review performance and adjust timing monthly

## Output

A scheduled queue with approval and pause controls.

## Quality checks

- Nothing publishes without approval
- Queue can be paused instantly
- Timing based on analytics, not guesses

## Limits

- Scheduled posts must be reviewed when news events change context
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
