---
name: tauri-testing
description: Test Tauri 2 frontends, Rust commands, IPC contracts, permissions, and packaged applications. Use when adding tests, diagnosing regressions, or preparing a Tauri change for review.
---

# Tauri testing

Start with the official [testing guide](https://v2.tauri.app/develop/tests/).

## Workflow

1. Run existing frontend tests and Rust tests before editing; identify the project's real scripts and target matrix.
2. Unit-test frontend state and adapters without requiring a WebView. Unit-test Rust validation, transformations, and error mapping with normal Rust tooling.
3. Test IPC at the boundary: valid payloads, malformed payloads, unknown commands, typed errors, and serialization compatibility.
4. Test security behavior explicitly: denied capability, scope escape attempts, untrusted paths/URLs, CSP failures, and remote-content restrictions.
5. Add platform-aware integration or end-to-end tests for packaged behavior where the feature uses OS APIs. Run `cargo test`, frontend tests, and the project's Tauri build/check command.

## Safe defaults

- Prefer deterministic assertions over sleeps and screenshots alone.
- Keep fixtures isolated and never use real credentials, personal files, or production endpoints.
- Treat a passing dev build as insufficient evidence for packaging, permissions, or updater behavior.
- Record OS, architecture, Tauri CLI, crate, frontend package, and plugin versions for failures.
