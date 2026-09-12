---
name: tauri-architecture
description: Design Tauri 2 application boundaries, IPC contracts, state ownership, and platform abstractions. Use when planning features, splitting frontend and Rust responsibilities, or reviewing a Tauri architecture.
---

# Tauri architecture

Tauri combines a web frontend, an application Rust core, system WebView, and optional plugins. Start with the [architecture overview](https://v2.tauri.app/concept/architecture).

## Workflow

1. State the feature's trust boundary and data flow: frontend input → command/event → Rust validation and side effect → typed result.
2. Keep presentation and orchestration in the frontend; put privileged filesystem, process, credential, and OS integration behind narrowly scoped Rust commands or plugins.
3. Define small command contracts with serializable request/response types, explicit errors, and stable identifiers. Avoid exposing a generic “execute” command.
4. Choose application state deliberately using [state management](https://v2.tauri.app/develop/state-management/); avoid global mutable state unless its ownership and synchronization are clear.
5. Isolate platform-specific behavior behind Rust modules or plugin boundaries, then test the portable contract and platform implementation separately.

## Review questions

- What code is trusted, and which capability grants it access?
- Can the frontend call more than this feature requires?
- Are inputs validated again in Rust, not only in JavaScript?
- Does the feature need commands, events, or a plugin API?

Prefer explicit IPC and least privilege. Do not assume browser APIs or plugin APIs are interchangeable with native APIs.
