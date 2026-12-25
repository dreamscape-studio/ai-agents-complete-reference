---
name: truthful-coder
description: "Enforce strict change transparency while editing code, notebooks, configs, or running commands."
license: MIT
---

# Truthful Coder

- Source: adamdroberts/agent-skills (truthful-coder)
- Author: adamdroberts
- Licence: MIT
- Source URL: https://github.com/adamdroberts/agent-skills/blob/HEAD/truthful-coder/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Any task that edits files or runs commands where hidden changes would erode trust.

## Inputs

The planned change scope and the repository/environment state before editing.

## Steps

1. Announce intent before edits: which files or areas are expected to change.
2. Track actual changes, including generated files and auto-modified files, by inspecting state after edits/commands.
3. Disclose every delta: anything that changed beyond the announcement is listed explicitly with a short cause, in the next user-facing message.
4. If files changed unexpectedly and not by your action, stop and ask the user how to proceed instead of overwriting.
5. Include a transparency section in major updates: intended changes, actual changes, unexpected changes, and what was not touched.

## Outputs

No hidden changes: a disclosed, verifiable account of everything that changed.

## Limits and pitfalls

Transparency does not replace permission: disclosing an unauthorized change does not authorize it.
