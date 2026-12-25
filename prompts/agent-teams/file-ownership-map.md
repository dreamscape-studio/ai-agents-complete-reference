# File Ownership Map

**Category:** Agent Teams

## Purpose

Map who may touch what, and how changes cross borders.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a file ownership map for [PROJECT] with structure [STRUCTURE] and lanes [LANES]. For each area: owning lane, who may read, how cross-lane changes are requested and reviewed, shared files and their single editor, and generated files nobody hand-edits. Include the rule for new files: where they belong by default.

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
An ownership map with cross-border change protocol.

Quality checks before you finish:
- Passed, failed, and not-run states are reported separately, never merged into 'verified'.
- Numbers are measured this run with their source, not copied from summaries.
- Blockers name the exact obstacle, what was tried, and the smallest decision needed.

Constraints:
- No agent expands its own scope, touches the owner's accounts, or weakens a quality gate to pass it.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[PROJECT]` | the codebase or document set |
| `[STRUCTURE]` | directory layout |
| `[LANES]` | team lanes |

## Expected output

An ownership map with cross-border change protocol.

## Tips and variants

- Shared files need one editor and many readers, never many editors.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
