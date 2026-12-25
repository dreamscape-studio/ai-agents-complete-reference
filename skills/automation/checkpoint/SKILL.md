---
name: checkpoint
description: "Use when: Saving work state safely mid-task so a later session can resume without loss."
license: Apache-2.0
---

# Session Checkpoint

- Source: victoralcazardev/skills (`checkpoint`)
- Author: Victor Alcazar (victoralcazardev)
- Licence: Apache-2.0
- Source URL: https://github.com/victoralcazardev/skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Saving work state safely mid-task so a later session can resume without loss.

## Inputs

Current task state, uncommitted changes, next steps, blockers.

## Steps

1. Record goal, done, in-progress, next step, and blockers in a short handoff note.
2. List changed files and whether each is verified, unverified, or known-broken.
3. Commit work-in-progress only when authorized and clearly labeled; never mix unrelated changes.
4. Note exact commands to resume and checks still owed.
5. Keep the handoff short enough to be read first in the next session.

## Outputs

Checkpoint handoff with state, file list, verification status, and resume commands.

## Limits and pitfalls

A checkpoint must not claim unverified work is done. Do not push or deploy as part of checkpointing unless explicitly asked.
