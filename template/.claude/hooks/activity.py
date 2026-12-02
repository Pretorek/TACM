#!/usr/bin/env python3
"""Records which files a session reads and writes, for `tacm.py receipt`.

One JSON line per tool call in `.tacm/activity/<session id>.jsonl` (git-ignored).
Paths only and sizes, never content. Zero tokens: the model never sees this output.
"""
import json
import os
import sys
import time
from pathlib import Path

KEEP = 30   # newest session logs kept

try:
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")).resolve()
    payload = json.load(sys.stdin)
    tool = payload.get("tool_name") or ""
    tin = payload.get("tool_input") or {}
    target = tin.get("file_path") or tin.get("notebook_path") or ""
    if not target:
        sys.exit(0)
    path = Path(target)
    path = (path if path.is_absolute() else root / path).resolve()
    try:
        rel = path.relative_to(root).as_posix()
    except ValueError:
        sys.exit(0)             # outside the space: not ours to count
    size = path.stat().st_size if path.is_file() else 0
    session = "".join(c for c in str(payload.get("session_id") or "session") if c.isalnum() or c in "-_")[:64]
    log_dir = root / ".tacm" / "activity"
    log_dir.mkdir(parents=True, exist_ok=True)
    with open(log_dir / f"{session}.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "tool": tool, "path": rel, "bytes": size}) + "\n")
    logs = sorted(log_dir.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    for old in logs[:-KEEP]:
        old.unlink()
except Exception:            # a logging hook must never break the session
    pass
sys.exit(0)
