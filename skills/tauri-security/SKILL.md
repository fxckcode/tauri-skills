---
name: tauri-security
description: Harden Tauri 2 applications with capabilities, permissions, scopes, CSP, and trust-boundary review. Use when exposing native APIs, adding plugins, handling untrusted content, or auditing a Tauri app.
---

# Tauri security

Use the official [security model](https://v2.tauri.app/security/) as the source of truth.

## Workflow

1. Inventory frontend origins, windows/webviews, commands, plugins, remote content, and data crossing IPC.
2. Define capabilities per window or webview in `src-tauri/capabilities/`. Grant only the required permission identifiers; review merged capabilities because permissions combine across matching windows.
3. Add scopes that constrain resources where supported, and enforce validation in Rust as defense in depth. Inspect generated capability schemas for the installed version.
4. Configure a restrictive [CSP](https://v2.tauri.app/security/csp/) appropriate to the frontend; avoid wildcard sources and do not weaken it to “fix” an unexplained failure.
5. Test denied access, malformed input, navigation, remote content, and production builds. Record the intended authority for each privileged operation.

## Rules

- Never ship private keys, tokens, or secrets in frontend code or updater artifacts.
- Do not enable remote API access or broad filesystem/process permissions without a documented threat model.
- Treat third-party plugins as privileged Rust code and audit their permissions and source.
- Use [capabilities](https://v2.tauri.app/security/capabilities/) and [permissions](https://v2.tauri.app/security/permissions/) together; neither replaces input validation.
