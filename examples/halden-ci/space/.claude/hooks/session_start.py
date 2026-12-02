#!/usr/bin/env python3
"""Greets the user when a session opens in a TACM space: one line, shown to the user only."""
import json
import os
import re
import sys
from pathlib import Path

try:
    sys.stdin.read()
except Exception:
    pass

root = Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")).resolve()
index = root / "index.md"
try:
    text = index.read_text(encoding="utf-8")
except OSError:
    sys.exit(0)

profile = re.search(r"^profile:\s*\[(.*?)\]", text, re.M)
configured = bool(profile and profile.group(1).strip())
name = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), "TACM space")
if configured:
    msg = f"◆ TACM · {name} · type /start to open the session"
else:
    msg = "◆ TACM · this space is not configured yet · type /tacm setup (three questions)"
print(json.dumps({"systemMessage": msg}))
sys.exit(0)
