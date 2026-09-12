---
name: tauri-release
description: Build, sign, package, update, and distribute Tauri 2 applications safely. Use when preparing a release, configuring installers, setting up updates, or diagnosing packaging failures.
---

# Tauri release

## Workflow

1. Confirm version alignment across frontend packages, `src-tauri/Cargo.toml`, app configuration, plugins, and lockfiles. Run the full test suite and a clean production build.
2. Follow [distribution](https://v2.tauri.app/distribute/) for the target OSes and verify required signing, packaging, and platform dependencies in CI.
3. For updates, follow the [updater guide](https://v2.tauri.app/plugin/updater/): generate artifacts, configure the public key and endpoint, keep the private signing key out of the repository, and test signature rejection.
4. Publish checksums/signatures and release notes that identify supported platforms, known limitations, migrations, and rollback steps.
5. Install the produced artifacts in clean environments and verify launch, permissions, upgrade, downgrade policy, and uninstall behavior.

## Safe defaults

- Build in reproducible, isolated CI jobs; do not sign locally with an untracked key by default.
- Store signing private keys and updater credentials in a secret manager with restricted access; never print their values and never commit them to the repository.
- Use TLS endpoints and validate update metadata/artifacts before installation.
- Do not claim cross-platform support until each target artifact has been built and smoke-tested.
- Packaging keys and updater configuration are version-sensitive; confirm exact fields in the installed plugin/CLI docs.
