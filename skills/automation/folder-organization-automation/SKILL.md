---
name: folder-organization-automation
description: "Use when rules automatically file downloads and documents into the right folders."
license: MIT
---

# Folder Organization Automation

## When to use

Download and desktop folders become dumping grounds.

## Inputs

- File types and sources
- Folder structure wanted
- Naming conventions
- Exceptions to never move

## Steps

1. Define destination folders by project or type
2. Write rules by file type, source app, or name pattern
3. Send uncertain files to a review folder, not a guess
4. Run rules on a schedule or on folder change
5. Log every move for undo

## Output

Filing rules with a review folder and move log.

## Quality checks

- No file moved without a log entry
- Uncertain files wait for review
- Downloads folder stays near-empty

## Limits

- Never auto-move files from application-managed folders
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
