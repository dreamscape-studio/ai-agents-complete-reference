---
name: spring-security-oauth2-resource
description: "Use when: Spring API must validate JWTs from external IdP."
license: MIT
---

# Spring Security OAuth2 Resource

Category: backend

## When to use

Spring API must validate JWTs from external IdP. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Issuer url
- Audience
- Scopes
- Role mapping

## Steps

1. Configure oauth2ResourceServer jwt with issuer-uri discovery.
2. Validate audience claim explicitly; signature alone insufficient.
3. Map scopes/authorities with JwtAuthenticationConverter.
4. Method security with @PreAuthorize on service layer.
5. Test with mock JWTs via spring-security-test jwt() postprocessor.
6. Handle key rotation through JWKS caching defaults.

## Outputs

- JWT-secured API with scope enforcement.

## Limits and pitfalls

- Clock skew and expired tokens need clear 401 handling.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
