---
name: oauth2-pkce-mobile-flow
description: "Use when: Mobile OAuth flow vulnerable to code interception."
license: MIT
---

# OAuth2 Pkce Mobile Flow

Category: security

## When to use

Mobile OAuth flow vulnerable to code interception. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Identity provider
- App type
- Redirect uris

## Steps

1. Use authorization code flow with PKCE S256 challenge.
2. Register exact redirect URIs; custom schemes risk hijack.
3. Use system browser ASWebAuthenticationSession/Custom Tabs, not webview.
4. Validate state and nonce parameters on callback.
5. Store tokens in keychain/keystore with biometric option.
6. Handle refresh token rotation and family revocation.

## Outputs

- PKCE-secured mobile login flow.

## Limits and pitfalls

- Embedded webviews leak credentials to host app; banned by providers.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
