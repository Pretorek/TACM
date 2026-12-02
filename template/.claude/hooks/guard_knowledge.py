#!/usr/bin/env python3
"""Blocks writes to knowledge/ while a flow runs in auto mode.

A flow in `hitl: auto` creates `work/flows/.auto-run` when it starts and removes it at
handoff. While that file exists, nothing may land in knowledge/ without a human.
"""
import json
import os
import sys
from pathlib import Path

root = Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")).resolve()
try:
    payload = json.load(sys.stdin)
except json.JSONDecodeError:
    sys.exit(0)

target = (payload.get("tool_input") or {}).get("file_path") or ""
if not target or not (root / "work/flows/.auto-run").exists():
    sys.exit(0)

path = Path(target)
path = (path if path.is_absolute() else root / path).resolve()
if path.is_relative_to(root / "knowledge"):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "A flow is running in auto mode: write proposals to its handoff.md, never to knowledge/.",
        }
    }))
sys.exit(0)
