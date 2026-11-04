#!/usr/bin/env python3
"""Repository checks for latestaiagents/agent-skills.

Run from the repository root:  python3 scripts/validate.py

Checks:
  1. Every SKILL.md starts with YAML frontmatter that has `name` and `description`;
     `name` matches the skill's directory name (under skills/), uses lowercase letters,
     digits, and hyphens (max 64), and avoids "claude"/"anthropic"; `description`
     is at most 1,024 characters.
  2. Skill names under skills/ are unique.
  3. .claude-plugin/marketplace.json and every plugin.json parse as JSON.
  4. Every marketplace `source` and every declared `skills` path exists.
  5. Plugin copies of skills/ content are byte-identical to the canonical file
     (see "Canonical sources" in CLAUDE.md). Known divergent pairs are reported, not failed.
Prints counts derived from the tree. Exits 1 on any error.
"""
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
errors: list[str] = []
notes: list[str] = []

# Plugin copies that must stay identical to their canonical skills/ source.
SYNCED_COPIES = {
    "plugins/developer-toolkit/skills": "skills/developer",
    "plugins/agent-architect/skills": "skills/mlops/agent-architect",
    "plugins/security-guardian/skills": "skills/security",
}
# Plugin skills that are a separate write-up of a same-named canonical skill.
DIVERGENT_COPIES = {"plugins/rag-architect/skills": "skills/rag-architect"}


def frontmatter(path: Path) -> dict[str, str] | None:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields: dict[str, str] = {}
    key = None
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if km:
            key = km.group(1)
            value = km.group(2).strip()
            fields[key] = "" if value in ("|", ">", "|-", ">-") else value
        elif key and line.startswith((" ", "\t")):
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields


def skill_files(base: str) -> list[Path]:
    return sorted(Path(base).rglob("SKILL.md"))


# 1-2. Frontmatter and names
canonical_names: dict[str, Path] = {}
for f in skill_files("skills") + skill_files("plugins"):
    fm = frontmatter(f)
    if fm is None:
        errors.append(f"{f}: missing or malformed frontmatter")
        continue
    for key in ("name", "description"):
        if not fm.get(key):
            errors.append(f"{f}: frontmatter has no `{key}`")
    name = fm.get("name", "")
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9-]+", name or "-"):
        errors.append(f"{f}: name must be lowercase letters, digits, hyphens, max 64 chars")
    if "claude" in name or "anthropic" in name:
        errors.append(f"{f}: name must not contain 'claude' or 'anthropic'")
    if len(fm.get("description", "")) > 1024:
        errors.append(f"{f}: description longer than 1,024 characters")
    if str(f).startswith("skills/"):
        if fm.get("name") != f.parent.name:
            errors.append(f"{f}: name `{fm.get('name')}` != directory `{f.parent.name}`")
        if fm.get("name") in canonical_names:
            errors.append(f"{f}: duplicate skill name (also {canonical_names[fm['name']]})")
        canonical_names[fm.get("name", "")] = f

# 3-4. Manifests
def load(p: str):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errors.append(f"{p}: invalid JSON ({e})")
        return None

market = load(".claude-plugin/marketplace.json")
plugin_jsons = [".claude-plugin/plugin.json"] + sorted(str(p) for p in Path("plugins").glob("*/.claude-plugin/plugin.json"))
for pj in plugin_jsons:
    d = load(pj)
    if d is None:
        continue
    root = Path(pj).parent.parent
    for s in d.get("skills", []) if isinstance(d.get("skills"), list) else [d.get("skills")] if d.get("skills") else []:
        if not (root / s).is_dir():
            errors.append(f"{pj}: skills path {s} does not exist")

if market:
    for e in market.get("plugins", []):
        src = e.get("source")
        if isinstance(src, str):
            if not (ROOT / src).is_dir():
                errors.append(f"marketplace entry {e['name']}: source {src} does not exist")
            for s in e.get("skills", []):
                if not (ROOT / src / s).is_dir():
                    errors.append(f"marketplace entry {e['name']}: skills path {s} does not exist under {src}")

# 5. Plugin copies
def by_name(base: str) -> dict[str, Path]:
    return {f.parent.name: f for f in skill_files(base)}

for copy_dir, canon_dir in SYNCED_COPIES.items():
    canon = {frontmatter(f).get("name"): f for f in skill_files(canon_dir) if frontmatter(f)}
    for f in skill_files(copy_dir):
        name = (frontmatter(f) or {}).get("name")
        src = canon.get(name)
        if src is None:
            errors.append(f"{f}: no canonical skill named `{name}` in {canon_dir}")
        elif src.read_bytes() != f.read_bytes():
            errors.append(f"{f}: differs from canonical {src} (copy the canonical file)")
for copy_dir, canon_dir in DIVERGENT_COPIES.items():
    notes.append(f"{copy_dir}: {len(skill_files(copy_dir))} skills are separate write-ups of {canon_dir} (not synced)")

# Counts
cmd_root = len(list(Path("commands").glob("*.md")))
cmd_plugins = len(list(Path("plugins").glob("*/commands/*.md")))
packs = sorted({str(f.parent.parent) for f in skill_files("skills")})
print(f"Canonical skills (skills/): {len(skill_files('skills'))} in {len(packs)} suites")
print(f"Plugin skills (plugins/):  {len(skill_files('plugins'))}")
print(f"Commands: {cmd_root} root + {cmd_plugins} in plugins")
if market:
    print(f"Marketplace entries: {len(market.get('plugins', []))}")
for n in notes:
    print(f"note: {n}")
for e in errors:
    print(f"error: {e}")
sys.exit(1 if errors else 0)
