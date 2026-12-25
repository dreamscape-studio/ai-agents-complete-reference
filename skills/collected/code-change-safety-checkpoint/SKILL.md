---
name: code-change-safety-checkpoint
description: "Preserve a credible rollback path before materially risky edits."
license: MIT
---

# Code Change Safety Checkpoint

- Source: TheGoat395/Agent-Skills (skills/code-change-safety-checkpoint)
- Author: TheGoat395 and contributors
- Licence: MIT
- Source URL: https://github.com/TheGoat395/Agent-Skills/blob/HEAD/skills/code-change-safety-checkpoint/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Changes with nontrivial blast radius: files may be deleted/moved/regenerated/mass-edited, the repo has uncommitted changes, or shared behaviour, routing, deployment config, generated assets, or build tooling is touched. Skip heavy steps for tiny read-only or single-line work unless asked.

## Inputs

Repository state (git status/branch), the planned edit scope, and existing backup/restore conventions.

## Steps

1. Inspect state before editing (for example git status --short --branch in a git repo) and note uncommitted work that must not be lost.
2. Choose the lightest credible checkpoint: commit/branch, restore-point copy, or patch export — and verify it exists and is readable.
3. State the rollback steps before editing, not after something breaks.
4. After the change, verify the result and say whether the checkpoint can be retired or must be kept.

## Outputs

A verified way back, named before the risky edit begins.

## Limits and pitfalls

A checkpoint that was never verified is not a rollback plan.
