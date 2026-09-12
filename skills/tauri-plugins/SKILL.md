---
name: tauri-plugins
description: Select, install, configure, and author Tauri 2 plugins without widening application authority unnecessarily. Use when integrating a Tauri plugin or designing reusable native functionality.
---

# Tauri plugins

## Workflow

1. Identify the official or maintained plugin and check its Tauri 2 compatibility, supported platforms, crate/npm versions, permissions, and security notes.
2. Install the Rust and JavaScript sides using the plugin's official instructions; preserve the project's package manager and lockfiles.
3. Register and initialize the plugin in the application builder as documented. Do not infer registration names from package names.
4. Add the smallest capability permissions and scopes needed. Inspect generated schemas and plugin source when permission behavior is unclear.
5. Exercise the plugin on every target platform it claims to support, including denied permission and unavailable-platform behavior.

For custom plugins, follow [plugin development](https://v2.tauri.app/develop/plugins/) and keep the public API, commands, permissions, scopes, and platform implementations explicit.

## Safe defaults

- Prefer official Tauri plugins or well-maintained sources with auditable code.
- Pin compatible versions and review changelogs before upgrades; plugin APIs are independently versioned.
- Never grant a plugin more authority than the feature needs.
- Do not copy a Tauri 1 plugin recipe into Tauri 2 without verifying its current documentation.
