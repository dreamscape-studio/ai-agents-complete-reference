---
name: electron-app-security
description: "Use when: Electron desktop app security hardening."
license: MIT
---

# Electron App Security

Category: platforms

## When to use

Electron desktop app security hardening. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Renderer content
- Ipc surface
- Auto-update

## Steps

1. Context isolation on, nodeIntegration off always.
2. Preload script exposing narrow contextBridge API.
3. Validate IPC sender and arguments in main process.
4. Content Security Policy for renderer pages.
5. Code sign and notarise; auto-update over HTTPS with signature check.
6. Sandbox renderers where possible.

## Outputs

- Hardened Electron app with narrow IPC.

## Limits and pitfalls

- Loading remote content in renderer magnifies XSS impact.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
