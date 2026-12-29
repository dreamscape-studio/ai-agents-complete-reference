---
name: toast-notification-design
description: "Use when designing transient toast messages for success, errors, and undo actions."
license: MIT
---

# Toast Notification Design

## When to use

Actions need feedback without interrupting the user.

## Inputs

- Events needing feedback
- Undo availability
- Message length
- Platform conventions

## Steps

1. Reserve toasts for confirmations and reversible actions
2. Write messages that name what happened
3. Add undo where the action is reversible
4. Set duration by message length and never auto-dismiss errors needing action
5. Stack and position rules that avoid covering primary actions

## Output

A toast specification with message examples.

## Quality checks

- Messages state outcomes plainly
- Undo offered for destructive actions
- Toasts never cover the main action button

## Limits

- Critical errors need persistent UI, not a disappearing toast
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
