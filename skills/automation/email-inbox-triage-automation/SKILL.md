---
name: email-inbox-triage-automation
description: "Use when setting up rules that sort, label, and flag incoming email automatically."
license: MIT
---

# Email Inbox Triage Automation

## When to use

An inbox receives more mail than manual sorting handles.

## Inputs

- Mail provider and rule features
- Sender and subject patterns
- Folders or labels wanted
- Messages that must never be auto-filed

## Steps

1. List recurring senders and group them by action needed
2. Create labels for action, waiting, reference, and bulk
3. Write rules from most specific to most general
4. Test rules on existing mail before applying to new mail
5. Review the action label daily and tune rules weekly

## Output

A rule set with labels and a review routine.

## Quality checks

- Important mail never auto-archived unseen
- Rules tested on old mail first
- Inbox reaches near-zero by design, not deletion

## Limits

- Automation must not delete mail without explicit user approval
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
