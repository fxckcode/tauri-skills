# Contributing

Contributions that make Tauri 2 work clearer, safer, or easier to verify are welcome.

## Workflow

1. Fork the repository and create a focused branch.
2. Edit one skill or add a narrowly scoped skill under `skills/<name>/SKILL.md`.
3. Use the official Tauri v2 documentation as the primary source. Link the exact page for non-obvious guidance.
4. Keep each description trigger-specific and each skill independently useful.
5. Run `python3 scripts/validate.py`.
6. Open a pull request using the template.

## Skill requirements

Every skill must have a matching directory name, a `SKILL.md`, YAML frontmatter with `name` and `description`, a description containing `Use when`, practical steps, safe defaults, and official Tauri links. Put long or version-sensitive material in a `references/` file.

Use Markdown, clear headings, fenced commands, and Conventional Commits. Do not include secrets, unverified APIs, or instructions that weaken application security.
