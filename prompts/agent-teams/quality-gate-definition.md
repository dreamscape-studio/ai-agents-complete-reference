# Quality Gate Definition

**Category:** Agent Teams

## Purpose

Define gates that cannot silently pass.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Define quality gates for [PROJECT] deliveries. For each gate: what is checked, the exact command or evidence, pass threshold, who runs it, and what happens on failure. Include the rule that a red gate blocks release, never the artifact's honesty: exit codes and results are reported as measured, and weakening a gate to pass it is forbidden. Release type: [RELEASE_TYPE].

How to work:
1. Reserve accounts, publishing, spending, and approvals to the human owner.
2. Give every task one owner, exclusive scope, and a reviewer who is not the executor.
3. Require evidence for every claim and explicit NOT TESTED declarations.

Output format:
A gate set with evidence, thresholds, and failure behaviour.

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
| `[PROJECT]` | the deliverable type |
| `[RELEASE_TYPE]` | internal, beta, or public release |

## Expected output

A gate set with evidence, thresholds, and failure behaviour.

## Tips and variants

- A gate that can be waived silently is decoration; log every waiver.
- Variant: shrink the team size in the prompt to see which roles merge safely when fewer agents are available.
