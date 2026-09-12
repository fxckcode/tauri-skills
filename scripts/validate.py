#!/usr/bin/env python3
"""Dependency-free structural and local-link checks for this skills repo."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
skills = ROOT / "skills"
expected = {
    "tauri-setup",
    "tauri-architecture",
    "tauri-frontend",
    "tauri-rust",
    "tauri-security",
    "tauri-plugins",
    "tauri-testing",
    "tauri-release",
    "tauri-mobile",
}
EXPECTED_SKILL_COUNT = 9
actual = {p.name for p in skills.iterdir() if p.is_dir()} if skills.exists() else set()
missing = expected - actual
unexpected = actual - expected
if missing:
    errors.append(f"missing required skills: {', '.join(sorted(missing))}")
if unexpected:
    errors.append(f"unexpected skills: {', '.join(sorted(unexpected))}")
if len(actual) != EXPECTED_SKILL_COUNT:
    errors.append(f"expected {EXPECTED_SKILL_COUNT} skills, found {len(actual)}")

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FIELD_RE = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*):[ \t]*(.*)$")
REQUIRED_FIELDS = {"name", "description"}


def parse_frontmatter(text: str, path: Path) -> dict[str, str] | None:
    """Parse this repo's deliberately small YAML subset without dependencies."""
    if not text.startswith("---\n"):
        errors.append(f"{path.relative_to(ROOT)} lacks opening frontmatter")
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        errors.append(f"{path.relative_to(ROOT)} has unterminated frontmatter")
        return None

    fields: dict[str, str] = {}
    for number, line in enumerate(text[4:end].splitlines(), start=2):
        if not line.strip():
            errors.append(f"{path.relative_to(ROOT)} frontmatter line {number} is blank")
            continue
        match = FIELD_RE.fullmatch(line)
        if not match:
            errors.append(f"{path.relative_to(ROOT)} frontmatter line {number} is not a scalar field")
            continue
        key, value = match.groups()
        if key in fields:
            errors.append(f"{path.relative_to(ROOT)} repeats frontmatter field {key!r}")
        if not value.strip():
            errors.append(f"{path.relative_to(ROOT)} frontmatter field {key!r} is empty")
        if value != value.strip():
            errors.append(f"{path.relative_to(ROOT)} frontmatter field {key!r} has surrounding whitespace")
        if value.startswith(("|", ">", "[", "{", "&", "*", "!")):
            errors.append(f"{path.relative_to(ROOT)} frontmatter field {key!r} must be a plain scalar")
        fields[key] = value

    unknown = set(fields) - REQUIRED_FIELDS
    if unknown:
        errors.append(f"{path.relative_to(ROOT)} has unsupported frontmatter fields: {', '.join(sorted(unknown))}")
    missing_fields = REQUIRED_FIELDS - set(fields)
    if missing_fields:
        errors.append(f"{path.relative_to(ROOT)} missing frontmatter fields: {', '.join(sorted(missing_fields))}")
    return fields


for directory in sorted(skills.glob("*/")):
    doc = directory / "SKILL.md"
    if not doc.is_file():
        errors.append(f"{directory.relative_to(ROOT)} lacks SKILL.md")
        continue
    text = doc.read_text(encoding="utf-8")
    fields = parse_frontmatter(text, doc)
    if fields is None:
        continue

    name = fields.get("name", "")
    description = fields.get("description", "")
    label = str(doc.relative_to(ROOT))
    if len(name) > 64 or not NAME_RE.fullmatch(name):
        errors.append(f"{label} name must be lowercase alphanumeric words joined by single hyphens (max 64 chars)")
    if name != directory.name:
        errors.append(f"{label} name must match directory ({directory.name!r})")
    if not description:
        errors.append(f"{label} description must be non-empty")
    if len(description) > 1024:
        errors.append(f"{label} description must be at most 1024 characters")
    if "Use when" not in description:
        errors.append(f"{label} description must contain 'Use when'")

    body_start = text.find("\n---\n", 4) + len("\n---\n")
    body = text[body_start:]
    headings = re.findall(r"^(#{1,6})[ \t]+(.+?)[ \t]*$", body, re.MULTILINE)
    if not any(level == "#" for level, _ in headings):
        errors.append(f"{label} must contain a level-one title")
    if not re.search(r"^##[ \t]+Workflow[ \t]*$", body, re.MULTILINE):
        errors.append(f"{label} must contain a '## Workflow' heading")
    content = re.sub(r"^#{1,6}[ \t]+.+$", "", body, flags=re.MULTILINE).strip()
    if not content:
        errors.append(f"{label} must contain content after frontmatter")
    if "https://v2.tauri.app/" not in text:
        errors.append(f"{label} must link official Tauri v2 docs")

# Validate relative Markdown links without requiring network access.
for doc in [ROOT / "README.md", ROOT / "CONTRIBUTING.md", *skills.glob("*/**/*.md")]:
    if not doc.is_file():
        continue
    for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = (doc.parent / target.split("#", 1)[0]).resolve()
        if not path.exists():
            errors.append(f"{doc.relative_to(ROOT)} links to missing {target}")

if errors:
    print("Validation failed:", *[f"- {e}" for e in errors], sep="\n")
    sys.exit(1)
print(f"Validated {len(actual)} skills, strict frontmatter, required headings/content, official links, and local Markdown links.")
