#!/usr/bin/env python3
"""Validate every skills/<name>/SKILL.md: frontmatter, name == folder, version, links."""
import re, sys, pathlib, yaml

root = pathlib.Path(__file__).resolve().parent.parent
errors = []
for skill in sorted((root / "skills").iterdir()):
    if not skill.is_dir():
        continue
    f = skill / "SKILL.md"
    if not f.exists():
        errors.append(f"{skill.name}: missing SKILL.md")
        continue
    text = f.read_text()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{skill.name}: no frontmatter")
        continue
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        errors.append(f"{skill.name}: bad YAML ({e})")
        continue
    if fm.get("name") != skill.name:
        errors.append(f"{skill.name}: name '{fm.get('name')}' != folder")
    if not fm.get("description"):
        errors.append(f"{skill.name}: empty description")
    if not (fm.get("metadata") or {}).get("version"):
        errors.append(f"{skill.name}: missing metadata.version")
    for md in skill.rglob("*.md"):
        for link in re.findall(r"\]\((\.\./[^)#]+)\)", md.read_text()):
            if not (md.parent / link).resolve().exists():
                errors.append(f"{md.relative_to(root)}: broken link {link}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("all skills valid")
