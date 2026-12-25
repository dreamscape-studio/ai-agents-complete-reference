# Automating a Repetitive Office Task Playbook

[← Playbooks index](README.md)

## Goal

Turn a weekly manual chore into a reliable script or workflow that saves time without creating new risks.

## Prerequisites

- The task documented step by step as you currently do it
- Sample inputs and the expected outputs saved for testing
- Permission to automate, especially if data is sensitive

## Phases

### Phase 1: Map the task

1. Time the manual process and note every decision point and exception.
2. Separate the mechanical steps from the judgement steps; automate only the mechanical.

### Phase 2: Build the smallest version

1. Script the happy path first and run it on copies, never originals.
2. Log what the automation did so a human can audit it.

### Phase 3: Test the edges

1. Feed it empty, duplicate, and malformed inputs and make failures loud, not silent.
2. Compare outputs against your saved expected results.

### Phase 4: Roll out with a fallback

1. Run manual and automated in parallel for two cycles.
2. Document how to run it, how to stop it, and who owns it when you are away.

## Checkpoints

- [ ] Parallel run matched manual results twice
- [ ] Failures stop loudly with a clear message
- [ ] A colleague can run and stop it from your documentation

## Common errors

- Automating a broken process exactly as-is
- Silent failures that corrupt data for weeks
- No owner once the author changes roles
