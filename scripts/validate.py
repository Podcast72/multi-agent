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

skill_path = ROOT / "SKILL.md"
modes_path = ROOT / "references" / "modes.md"
registry_path = ROOT / "references" / "research-registry.md"
agent_path = ROOT / "agents" / "openai.yaml"

skill = skill_path.read_text(encoding="utf-8") if skill_path.exists() else ""
modes = modes_path.read_text(encoding="utf-8") if modes_path.exists() else ""
registry = registry_path.read_text(encoding="utf-8") if registry_path.exists() else ""
agent = agent_path.read_text(encoding="utf-8") if agent_path.exists() else ""

combined = "\n".join([skill, modes, registry, agent])
combined_lower = combined.lower()
skill_lower = skill.lower()
modes_lower = modes.lower()
agent_lower = agent.lower()

# Frontmatter
if not re.search(r"\A---\s*\nname:\s*multi-agent\s*$", skill, re.M):
    errors.append("SKILL.md frontmatter must contain name: multi-agent")

if not re.search(r"^description:\s*\S.+$", skill, re.M):
    errors.append("SKILL.md frontmatter must contain a non-empty description")

# Core phase model
for token in ["research", "plan", "execution", "validation"]:
    if token not in skill_lower:
        errors.append(f"SKILL.md missing required phase: {token.upper()}")

# Modes may be defined across SKILL.md + references/modes.md.
for mode in ["light", "deep", "max"]:
    if mode not in combined_lower:
        errors.append(f"missing required mode: {mode.upper()}")

# Core orchestration semantics
required_behaviors = {
    "research registry": ["research registry"],
    "adversarial review": ["adversarial"],
    "falsification": ["falsif", "challenge", "disprove"],
    "stop condition": ["stop condition", "stop-condition"],
}

for label, alternatives in required_behaviors.items():
    if not any(term in combined_lower for term in alternatives):
        errors.append(f"missing required behavior: {label}")

# v0.2.0 LIGHT invariants
light_requirements = {
    "LIGHT budget exhaustion signal": ["light_budget_exhausted"],
    "DEEP recommendation signal": ["recommended_mode: deep"],
    "LIGHT default": ["default", "light"],
    "one-subagent LIGHT bound": [
        "max 1 subagent",
        "maximum 1 subagent",
        "at most one subagent",
        "one subagent",
    ],
    "two-family LIGHT bound": [
        "max 2",
        "maximum 2",
        "at most two",
        "two approach",
    ],
}

for label, alternatives in light_requirements.items():
    if label == "LIGHT default":
        if not ("default" in combined_lower and "light" in combined_lower):
            errors.append(f"missing v0.2.0 invariant: {label}")
    elif not any(term in combined_lower for term in alternatives):
        errors.append(f"missing v0.2.0 invariant: {label}")

# MAX must be explicit-only / never automatic.
max_explicit_patterns = [
    r"max.{0,160}(?:never|not).{0,80}(?:auto|automatic)",
    r"(?:never|not).{0,80}(?:auto|automatic).{0,160}max",
    r"max.{0,160}explicit",
    r"explicit.{0,160}max",
    r"max.{0,160}manual",
    r"manual.{0,160}max",
]

if not any(
    re.search(pattern, combined_lower, re.S)
    for pattern in max_explicit_patterns
):
    errors.append("missing v0.2.0 invariant: MAX explicit-only")

# Bare/default invocation should point to LIGHT.
if not ("default" in agent_lower and "light" in agent_lower):
    errors.append("agents/openai.yaml does not appear to default to LIGHT")

# Placeholder detection
placeholder_patterns = [
    r"\{\{[^}]+\}\}",
    r"\bTODO\b",
    r"\bTBD\b",
]

for path in ROOT.rglob("*"):
    if (
        not path.is_file()
        or ".git" in path.parts
        or path.suffix in {".zip", ".pyc"}
    ):
        continue

    if path.name == "validate.py":
        continue

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue

    for pattern in placeholder_patterns:
        if re.search(pattern, text):
            errors.append(
                f"placeholder-like content in {path.relative_to(ROOT)}: {pattern}"
            )

if errors:
    print("VALIDATION: FAIL")
    for err in errors:
        print(f"- {err}")
    sys.exit(1)

print("VALIDATION: PASS")
print("- required skill files present")
print("- SKILL.md frontmatter present")
print("- LIGHT / DEEP / MAX available")
print("- RESEARCH / PLAN / EXECUTION / VALIDATION present")
print("- adversarial review + falsification semantics present")
print("- research registry present")
print("- LIGHT v0.2.0 orchestration bounds present")
print("- bare/default invocation resolves to LIGHT")
print("- MAX explicit-only semantics present")
print("- no residual template placeholders detected")
