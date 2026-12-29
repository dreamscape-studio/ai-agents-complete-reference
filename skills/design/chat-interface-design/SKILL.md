---
name: chat-interface-design
description: "Use when designing messaging screens with bubbles, input, and presence."
license: MIT
---

# Chat Interface Design

## When to use

Products include support chat, community, or direct messages.

## Inputs

- Conversation types
- Media and attachment needs
- Moderation features
- Platform conventions

## Steps

1. Distinguish sender and receiver beyond colour alone
2. Design message states: sending, sent, read, failed with retry
3. Keep input area with attachment and send actions thumb-friendly
4. Handle long messages, links, and images gracefully
5. Design empty conversation and blocked states

## Output

Chat screen designs with message states.

## Quality checks

- Failed messages can be retried
- Long content never breaks layout
- Sender identity is always clear

## Limits

- Messaging features carry privacy and moderation obligations
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
