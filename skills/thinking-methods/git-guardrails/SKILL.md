---
name: git-guardrails
description: Put explicit guards around version control so destructive commands are blocked or confirmed, history stays recoverable, and no secret ever enters the repository.
license: MIT
---

# Git Guardrails

Original wording of a well-known method; no third-party text copied.

## When to use
- Any repository where agents or several people commit, push, or rewrite history.
- Before giving an automated worker write access to a shared branch.
- Not for: a scratch repo nobody else touches and whose loss costs nothing.

## Steps
1. **List the destructive set.** Force push, hard reset, clean, branch deletion, history rewrite, committing secrets or huge binaries.
2. **Block or confirm each.** Hooks, protected branches, and tool permissions that refuse these by default; a human confirms the rare legitimate case explicitly.
3. **Keep recovery cheap.** Work on branches, commit small, tag known-good states, and know the reflog before you need it.
4. **Scan before commit.** Secret and large-file checks in pre-commit or CI; a secret that entered history is compromised, not just deleted.
5. **Verify the guardrails.** Deliberately attempt a blocked command in a scratch clone and confirm it is refused.

## Output
Guardrail set: destructive commands listed, block/confirm mechanism per command, recovery points, secret scan in place, refusal verified in a scratch clone.

## Limits
- Guardrails stop accidents, not malice; access control and review still matter.
- A guard everyone bypasses daily is miscalibrated; fix the workflow, not just the rule.
