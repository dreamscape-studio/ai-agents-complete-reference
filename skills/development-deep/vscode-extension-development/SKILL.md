---
name: vscode-extension-development
description: "Use when: VS Code extension with language features."
license: MIT
---

# VS Code Extension Development

Category: platforms

## When to use

VS Code extension with language features. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Features
- Language server needs
- Activation events

## Steps

1. Activate lazily onLanguage or onCommand events.
2. Use Language Server Protocol for cross-editor reuse.
3. Webview UI sparingly; prefer native tree views and quick picks.
4. Configuration schema in package.json contributes.
5. Test with @vscode/test-electron integration harness.
6. Publish via vsce with changelog and icon requirements.

## Outputs

- Published VS Code extension with lazy activation.

## Limits and pitfalls

- Extensions run in shared host; heavy work blocks editor.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
