---
name: tauri-desktop-app
description: "Use when: Tauri desktop app with web frontend and Rust core."
license: MIT
---

# Tauri Desktop App

Category: platforms

## When to use

Tauri desktop app with web frontend and Rust core. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Frontend framework
- Native needs
- Bundle targets

## Steps

1. Define Tauri commands in Rust with typed arguments.
2. Allowlist only needed APIs in tauri.conf capabilities.
3. Updater plugin with signed update manifests.
4. System tray and menu integration per platform conventions.
5. Test bundle installers dmg, msi, AppImage in CI matrix.
6. Measure binary size vs Electron alternative.

## Outputs

- Small signed Tauri app across platforms.

## Limits and pitfalls

- Webview differences across OS cause rendering inconsistencies.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
