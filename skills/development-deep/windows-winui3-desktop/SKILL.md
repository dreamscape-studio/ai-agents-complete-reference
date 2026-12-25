---
name: windows-winui3-desktop
description: "Use when: Windows desktop app with WinUI 3 and Windows App SDK."
license: MIT
---

# Windows Winui3 Desktop

Category: platforms

## When to use

Windows desktop app with WinUI 3 and Windows App SDK. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Ui needs
- Packaging msix
- .net version

## Steps

1. MVVM with CommunityToolkit.Mvvm source generators.
2. Package MSIX for Store or sideload with signing cert.
3. Handle window lifecycle and multiple windows explicitly.
4. Accessibility with AutomationProperties and keyboard focus.
5. Test on Windows 10 and 11 scaling factors.
6. Auto-update strategy via Store or MSIX appinstaller.

## Outputs

- Packaged WinUI 3 app with MVVM structure.

## Limits and pitfalls

- WinUI 3 gaps vs WPF require workarounds research.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
