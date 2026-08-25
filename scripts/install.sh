#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST_ROOT="${CODEX_HOME:-$HOME/.codex}/skills"
DEST="$DEST_ROOT/multi-agent"

mkdir -p "$DEST_ROOT"
rm -rf "$DEST"
mkdir -p "$DEST"

cp "$ROOT/SKILL.md" "$DEST/SKILL.md"
cp -R "$ROOT/agents" "$DEST/agents"
cp -R "$ROOT/references" "$DEST/references"

echo "Installed multi-agent to: $DEST"
echo "Run: python3 $ROOT/scripts/validate.py"
echo "Start a new Codex session and invoke: \$multi-agent deep <task>"
