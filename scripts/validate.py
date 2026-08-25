#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

required = [
    ROOT / "SKILL.md",
    ROOT / "agents" / "openai.yaml",
    ROOT / "references" / "modes.md",
    ROOT / "references" / "research-registry.md",
]

errors = []
for path in required:
    if not path.is_file():
        errors.append(f"missing required file: {path.relative_to(ROOT)}")

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8") if (ROOT / "SKILL.md").exists() else ""

if not re.search(r"\A---\s*\nname:\s*multi-agent\s*$", skill, re.M):
    errors.append("SKILL.md frontmatter must contain name: multi-agent")
if not re.search(r"^description:\s*\S.+$", skill, re.M):
    errors.append("SKILL.md frontmatter must contain a non-empty description")

for token in ["LIGHT", "DEEP", "MAX", "RESEARCH", "PLAN", "EXECUTION", "VALIDATION"]:
    if token not in skill:
        errors.append(f"SKILL.md missing required concept: {token}")

for phrase in ["research registry", "adversarial", "falsif", "stop condition"]:
    if phrase.lower() not in skill.lower():
        errors.append(f"SKILL.md missing required behavior: {phrase}")

placeholder_patterns = [r"\{\{[^}]+\}\}", r"\bTODO\b", r"\bTBD\b"]
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts or path.suffix in {".zip"}:
        continue
    if path.name == "validate.py":
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    for pattern in placeholder_patterns:
        if re.search(pattern, text):
            errors.append(f"placeholder-like content in {path.relative_to(ROOT)}: {pattern}")

if errors:
    print("VALIDATION: FAIL")
    for err in errors:
        print(f"- {err}")
    sys.exit(1)

print("VALIDATION: PASS")
print("- required skill files present")
print("- SKILL.md frontmatter present")
print("- LIGHT / DEEP / MAX present")
print("- adversarial review + research registry present")
print("- RESEARCH / PLAN / EXECUTION / VALIDATION present")
print("- no residual template placeholders detected")
