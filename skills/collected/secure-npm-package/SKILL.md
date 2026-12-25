---
name: secure-npm-package
description: "Set up an npm release process with no long-lived token to steal: trusted publishing, provenance, and manual approval."
license: MIT
---

# Secure Npm Package

- Source: evilmartians/agent-skills (skills/secure-npm-package)
- Author: Evil Martians
- Licence: MIT
- Source URL: https://github.com/evilmartians/agent-skills/blob/HEAD/skills/secure-npm-package/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Creating/publishing an npm package, or hardening an existing release workflow against supply-chain attacks and stolen tokens. Works with npm, pnpm, Yarn, Bun.

## Inputs

package.json (name, repository field), existing workflows, current publishing method, and the maintainer who can change npm/GitHub settings.

## Steps

1. Gather facts read-only first; ask all decisions together (dependency cooldown length, monorepo build-tool placement, missing repository field) in one message.
2. Hand the maintainer click-by-click instructions with resolved direct links for the settings only they can change (trusted publisher, staged publishing, require 2FA and disallow tokens); warn that disallowing tokens revokes existing ones.
3. Wait for explicit confirmation that settings are changed before touching repo files or running mutating commands.
4. Build in a separate job and pass artefacts; only the publish job gets id-token: write, installs no dependencies, uses no cache and no third-party actions beyond checkout/setup/download.
5. Publish with provenance and --ignore-scripts; add a dependency cooldown and disable postinstall scripts where the project allows.
6. Remove any NPM_TOKEN from workflows and repo secrets, and have the maintainer revoke the token itself.
7. For a brand-new package, the first release is manual with interactive 2FA, then apply the full settings checklist.

## Outputs

A release path where only one CI workflow can publish, every release needs maintainer approval, and no npm token exists.

## Limits and pitfalls

Never ask for or handle the maintainer's tokens or 2FA codes. Settings on npmjs.com/GitHub are the owner's clicks, not the agent's.
