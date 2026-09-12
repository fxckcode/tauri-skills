# Tauri Skills

Focused [Agent Skills](https://agentskills.io/specification) for building secure, maintainable [Tauri 2](https://v2.tauri.app/) applications. The collection is intentionally split by task so agents load only the guidance they need. It contains 9 focused skills, with a deeper navigable map of official Tauri 2 documentation in [references/official-docs.md](references/official-docs.md).

## Skills

| Skill | Use it for |
| --- | --- |
| [tauri-setup](skills/tauri-setup) | Create or migrate a Tauri 2 project and verify prerequisites |
| [tauri-architecture](skills/tauri-architecture) | Choose boundaries between frontend, Rust, plugins, and IPC |
| [tauri-frontend](skills/tauri-frontend) | Build frontend UI and invoke Tauri commands safely |
| [tauri-rust](skills/tauri-rust) | Implement commands, state, errors, and Rust tests |
| [tauri-security](skills/tauri-security) | Design capabilities, permissions, CSP, and trust boundaries |
| [tauri-plugins](skills/tauri-plugins) | Select, configure, or author Tauri 2 plugins |
| [tauri-testing](skills/tauri-testing) | Test frontend, Rust, IPC, and packaged behavior |
| [tauri-release](skills/tauri-release) | Build, sign, update, and distribute releases |
| [tauri-mobile](skills/tauri-mobile) | Develop, test, and distribute Android and iOS targets |

## Installation

### npx skills (recommended)

This repository currently exposes 9 installable skills:

```bash
npx skills add https://github.com/fxckcode/tauri-skills
# Or: npx skills add git@github.com:fxckcode/tauri-skills.git
```

### Manual installation (when the native client does not use `npx skills`)

The commands below clone the repository; the destination is an example, not a universal path. Prefer a project-local skills directory when the skill should travel with one project. Use the client’s documented user-global directory when it supports one, and copy or symlink the individual `skills/<name>/` directories if that client does not discover this repository layout directly. Confirm the exact directory for your installed client before installing globally.

### Claude Code

The `/plugin marketplace add` and `/plugin install` commands above are the preferred Claude Code route. For manual installation, clone into the project and expose the skill folders under that project's `.claude/skills/` directory, or use the user-global Claude Code skills directory documented for your installation:

```bash
git clone https://github.com/fxckcode/tauri-skills.git /path/to/project/.claude/tauri-skills
# If needed, copy/symlink /path/to/project/.claude/tauri-skills/skills/*
# into /path/to/project/.claude/skills/
```

### Codex

For a project-local install, clone somewhere in the project and copy/symlink `skills/*` into the project's configured skills directory. A common user-global example is `$CODEX_HOME/skills/tauri-skills` (often `~/.codex/skills/tauri-skills`), but Codex configuration may differ:

```bash
git clone https://github.com/fxckcode/tauri-skills.git /path/to/project/tauri-skills
# Or, when $CODEX_HOME is configured for global skills:
git clone https://github.com/fxckcode/tauri-skills.git "$CODEX_HOME/skills/tauri-skills"
```

### Cursor

For a project-local install, clone the repository and copy/symlink `skills/*` into the project's `.cursor/skills/` directory. Cursor's user-global location is installation-dependent; use the path documented by your Cursor version rather than assuming a universal path:

```bash
git clone https://github.com/fxckcode/tauri-skills.git /path/to/project/tauri-skills
mkdir -p /path/to/project/.cursor/skills
cp -R /path/to/project/tauri-skills/skills/* /path/to/project/.cursor/skills/
```

### OpenCode

For a project-local install, use the `.opencode/skills/` directory if enabled by your OpenCode configuration. User-global locations vary by OpenCode version and configuration, so consult its documentation before choosing a global path:

```bash
git clone https://github.com/fxckcode/tauri-skills.git /path/to/project/tauri-skills
mkdir -p /path/to/project/.opencode/skills
cp -R /path/to/project/tauri-skills/skills/* /path/to/project/.opencode/skills/
```

### Hermes

Clone the repository, then copy or symlink `skills/*` into `~/.hermes/skills/` or the active project's skill directory. Hermes users can also install through the compatible `npx skills` flow.

## Principles

- Official Tauri v2 documentation is the source of truth; links are included in every skill and indexed in the deeper [official navigation map](references/official-docs.md).
- Examples prefer least privilege, explicit configuration, and observable verification.
- Version-sensitive details are labeled; confirm generated schemas and CLI help against the installed toolchain.
- Skills contain workflows, not a replacement for the Tauri API reference.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md). Run `python3 scripts/validate.py` before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
