---
name: ansible
description: "Use when: Automating configuration management and application deployment with Ansible."
license: MIT
---

# Ansible

- Source: greedychipmunk/agent-skills (`ansible`)
- Author: Dawson Blackhouse (greedychipmunk)
- Licence: MIT
- Source URL: https://github.com/greedychipmunk/agent-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Automating configuration management and application deployment with Ansible.

## Inputs

Target hosts/inventory, desired state, secrets handling, change windows.

## Steps

1. Inventory hosts and group variables; keep secrets in a vault, never in plain text.
2. Write idempotent tasks and handlers; prefer modules over shell commands.
3. Use check mode and diff before applying to real hosts.
4. Tag tasks for selective runs and document required variables.
5. Test on a staging host or container first; verify services after the run.
6. Report changed/ok/failed counts per host with evidence.

## Outputs

Playbooks/roles, inventory structure, dry-run diff, and apply results.

## Limits and pitfalls

Idempotency is mandatory: a second run should change nothing. Do not run against production without approval.
