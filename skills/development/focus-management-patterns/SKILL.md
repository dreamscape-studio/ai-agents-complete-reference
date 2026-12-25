---
name: focus-management-patterns
description: "Use when: Modals, drawers, and dynamic content lose or strand focus."
license: MIT
---

# Focus Management Patterns

## When to use

Modals, drawers, and dynamic content lose or strand focus.

## Inputs

Overlay components; dynamic content areas; routing.

## Steps

1. Trap focus inside modal; return to invoker on close
2. Move focus to heading/content on route change
3. Announce async updates via live regions, not focus theft
4. Keep focus visible after list item deletion (next item)
5. Test with keyboard and screen reader

## Output

Focus behavior spec per overlay/dynamic pattern.

## Quality checks

- Trap+return verified
- live regions used
- deletion focus sensible

## Limits

Stealing focus for toasts interrupts screen-reader users.
