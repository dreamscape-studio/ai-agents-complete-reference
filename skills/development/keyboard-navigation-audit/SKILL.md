---
name: keyboard-navigation-audit
description: "Use when: Keyboard users cannot complete flows mouse users can."
license: MIT
---

# Keyboard Navigation Audit

## When to use

Keyboard users cannot complete flows mouse users can.

## Inputs

Key flows; component inventory; focus styles.

## Steps

1. Tab through flows recording order and traps
2. Ensure visible focus indicator on every interactive element
3. Add shortcuts only where they do not conflict with assistive tech
4. Manage focus on route change and modal open/close
5. Test skip-links and landmark navigation

## Output

Keyboard audit with focus-order fixes.

## Quality checks

- All actions keyboard-reachable
- focus always visible
- modals trap correctly

## Limits

Removing focus outlines for aesthetics locks out keyboard users.
