---
name: macos-swiftui-menu-bar-app
description: "Use when: macOS menu bar utility app development."
license: MIT
---

# macOS SwiftUI Menu Bar App

Category: platforms

## When to use

macOS menu bar utility app development. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Features
- Sandbox needs
- Distribution

## Steps

1. MenuBarExtra scene with window or menu style choice.
2. Launch at login via SMAppService registration.
3. Sandbox entitlements minimal; notarise for distribution outside Store.
4. Global hotkeys via Carbon or KeyboardShortcuts library.
5. Persist preferences with AppStorage and defaults suite.
6. Test light/dark menu bar appearance and icon template images.

## Outputs

- Notarised menu bar app with login item.

## Limits and pitfalls

- Menu bar apps hidden UI needs discoverable settings window.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
