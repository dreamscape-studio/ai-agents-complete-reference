---
name: email-attachment-filing
description: "Use when automatically saving email attachments to organised folders with naming rules."
license: MIT
---

# Email Attachment Filing

## When to use

Attachments are lost inside mailboxes.

## Inputs

- Senders or subjects to watch
- Destination folders
- Naming pattern
- File types allowed

## Steps

1. Match messages by sender, subject pattern, or label
2. Save attachments with date and sender in the name
3. Scan saved files with antivirus before opening
4. Log each saved file with its source message
5. Review the filing folder weekly for strays

## Output

Attachment filing rules with source log.

## Quality checks

- Every saved file traces to its message
- Files scanned before use
- Strays reviewed weekly

## Limits

- Attachments are a malware vector
- Never auto-open them
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
