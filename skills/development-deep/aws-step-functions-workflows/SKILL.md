---
name: aws-step-functions-workflows
description: "Use when: AWS Step Functions orchestration design."
license: MIT
---

# AWS Step Functions Workflows

Category: cloud

## When to use

AWS Step Functions orchestration design. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Workflow steps
- Error handling
- Human approvals

## Steps

1. State machine ASL with retry/catch per task.
2. Choice states routing by payload fields.
3. Parallel branches with result aggregation.
4. Wait for callback task tokens for human approval.
5. Express vs Standard workflow by duration and volume.
6. Local testing with Step Functions Local or SAM.

## Outputs

- Orchestrated workflow with error paths.

## Limits and pitfalls

- State transition costs at high volume add up.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
