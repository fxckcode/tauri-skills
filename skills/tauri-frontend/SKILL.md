---
name: tauri-frontend
description: Build Tauri 2 frontend code that calls native functionality through explicit IPC and remains testable. Use when implementing UI, invoking commands, handling events, or integrating a frontend framework with Tauri.
---

# Tauri frontend

## Workflow

1. Confirm the project's frontend framework and `@tauri-apps/api` version; use its installed types and the matching [frontend documentation](https://v2.tauri.app/start/frontend/).
2. Import only the API modules needed by the feature. Call a named command with a typed payload using the documented `invoke` API; do not construct arbitrary command names from user input.
3. Model loading, success, and error states. Normalize errors at the UI boundary without hiding the original diagnostic.
4. Use events for notifications or streams, not as an implicit request/response protocol. Unregister listeners when the component or view is destroyed.
5. Keep a browser-compatible adapter or mock for unit tests when the UI can run outside the Tauri WebView.

## Safe defaults

- Treat all frontend input as untrusted; Rust validates it again.
- Do not put secrets in frontend bundles, local storage, URLs, or command arguments.
- Avoid broad `window` or filesystem permissions just to make a UI prototype work.
- Follow [calling Rust](https://v2.tauri.app/develop/calling-rust/) and keep IPC payloads small and versioned when needed.

Check the generated API types and capability permissions before claiming a method exists; details can vary by package/plugin version.
