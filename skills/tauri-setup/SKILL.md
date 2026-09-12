---
name: tauri-setup
description: Create, inspect, or migrate Tauri 2 projects and verify their toolchains. Use when starting a Tauri app, adding Tauri to an existing frontend, or diagnosing setup failures.
---

# Tauri setup

## Workflow

1. Inspect the repository before changing it: frontend package manager/scripts, `src-tauri/Cargo.toml`, `tauri.conf.json`, capabilities, and lockfiles.
2. For a new app, prefer the official scaffold (`npm create tauri-app@latest` or the project's chosen package manager) rather than hand-writing generated files.
3. For an existing frontend, follow [Frontend independent](https://v2.tauri.app/start/frontend/) and keep the existing build command, dev URL, and output directory explicit in Tauri config.
4. Verify Rust, the Tauri CLI, the frontend runtime, and platform prerequisites using the official [prerequisites](https://v2.tauri.app/start/prerequisites/) page.
5. Run the project's package install, development command, and a production build. Report the exact command and first actionable failure.

## Safe defaults

- Preserve the existing lockfile and package manager.
- Do not overwrite configuration or generated icons without inspecting it first.
- Never copy Tauri 1 configuration into a Tauri 2 project without checking the migration guide.
- Treat generated schemas and plugin versions as authoritative for the installed project; see [version-sensitive guidance](../../references/version-sensitive.md).
