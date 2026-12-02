#!/usr/bin/env python3
"""Create a TACM space, or upgrade the framework files of an existing one.

    python3 install.py new <folder> [--git]        a fresh space from template/
    python3 install.py upgrade <folder> [--dry-run] framework files only; your content is never touched

Python 3.9+, standard library only. Works on macOS, Linux and Windows.

What `upgrade` replaces: commands, rules, hooks, agents and TACM's own skills in `.claude/`,
`capabilities/tools/tacm.py` and its live-map template, and `CLAUDE.md` except the block
that describes your space. What it merges: `.claude/settings.json` (your own settings and
hooks stay), `.gitignore`, `.ignore`, the `index.md` frontmatter, the skills in
`capabilities/index.md`. What it never touches: sources/, work/, knowledge/, artifacts/,
builds/, sessions/, archive/, NOTES.md, GUIDE.md, your own skills, tools and flows.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template"
VERSION = "1.1"

MANAGED = [                          # replaced on upgrade (relative to the space)
    ".claude/commands/start.md",
    ".claude/commands/close.md",
    ".claude/commands/tacm.md",
    ".claude/commands/flow.md",
    ".claude/rules/knowledge.md",
    ".claude/rules/save-points.md",
    ".claude/rules/work.md",
    ".claude/rules/flows.md",
    ".claude/rules/sources.md",
    ".claude/rules/builds.md",
    ".claude/hooks/guard_knowledge.py",
    ".claude/hooks/activity.py",
    ".claude/hooks/session_start.py",
    ".claude/agents/brief-writer.md",
    "capabilities/tools/tacm.py",
    "capabilities/tools/tacm_view.html",
]
MANAGED_DIRS = [                     # replaced as whole folders
    ".claude/skills/shaping-tacm-spaces",
    ".claude/skills/capturing-sources",
    ".claude/skills/building-from-knowledge",
]
CREATED_IF_MISSING = ["builds/index.md", "archive/.gitkeep", "capabilities/connectors/.gitkeep"]
OUR_HOOKS = re.compile(r"\.claude/hooks/(guard_knowledge|activity|session_start)\.py")
SPACE_START, SPACE_END = "<!-- tacm:space:start -->", "<!-- tacm:space:end -->"

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (OSError, ValueError):
        pass


def say(msg: str) -> None:
    print(msg)


# ---------------------------------------------------------------- new

def cmd_new(args) -> int:
    target = Path(args.folder).expanduser().resolve()
    if target.exists() and any(target.iterdir()):
        say(f"✗ {target} exists and is not empty. Choose a new folder, or use: install.py upgrade {args.folder}")
        return 2
    shutil.copytree(TEMPLATE, target, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__", ".DS_Store", ".tacm", "space.html"))
    say(f"✓ TACM {VERSION} space created: {target}")
    if args.git:
        if shutil.which("git"):
            subprocess.run(["git", "init", "-q"], cwd=target, check=False)
            say("✓ git repository initialised")
        else:
            say("· git not found: skipped git init")
    say("")
    say("Next:")
    say(f"  cd {target}")
    say("  claude")
    say("  /tacm setup        three questions, one preview, one click")
    say("")
    say("Then every day:  /start  →  just talk  →  💾 save points  →  /close")
    return 0


# ---------------------------------------------------------------- upgrade

class Plan:
    def __init__(self, dry: bool):
        self.dry = dry
        self.changes: list[str] = []

    def write(self, path: Path, text: str, why: str) -> None:
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old == text:
            return
        self.changes.append(f"{'~' if old is not None else '+'} {why}")
        if not self.dry:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

    def copy(self, src: Path, dst: Path, why: str) -> None:
        if dst.exists() and dst.read_bytes() == src.read_bytes():
            return
        self.changes.append(f"{'~' if dst.exists() else '+'} {why}")
        if not self.dry:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

    def copy_dir(self, src: Path, dst: Path, why: str) -> None:
        for f in sorted(p for p in src.rglob("*") if p.is_file() and p.name != ".DS_Store"):
            self.copy(f, dst / f.relative_to(src), f"{why}/{f.relative_to(src).as_posix()}")
        if dst.exists():
            for f in sorted(p for p in dst.rglob("*") if p.is_file()):
                if not (src / f.relative_to(dst)).exists():
                    self.changes.append(f"- {why}/{f.relative_to(dst).as_posix()} (no longer in TACM)")
                    if not self.dry:
                        f.unlink()


def merge_claude_md(space: Path, plan: Plan) -> None:
    new = (TEMPLATE / "CLAUDE.md").read_text(encoding="utf-8")
    cur_path = space / "CLAUDE.md"
    if cur_path.exists():
        cur = cur_path.read_text(encoding="utf-8")
        m = re.search(re.escape(SPACE_START) + r".*?" + re.escape(SPACE_END), cur, re.S)
        if m:
            new = re.sub(re.escape(SPACE_START) + r".*?" + re.escape(SPACE_END), lambda _m: m.group(0), new, flags=re.S)
        else:
            plan.changes.append("! CLAUDE.md has no space markers: your old file is kept as CLAUDE.md.bak")
            if not plan.dry:
                shutil.copy2(cur_path, space / "CLAUDE.md.bak")
    plan.write(cur_path, new, "CLAUDE.md (your space block kept)")


def merge_settings(space: Path, plan: Plan) -> None:
    ours = json.loads((TEMPLATE / ".claude/settings.json").read_text(encoding="utf-8"))
    path = space / ".claude/settings.json"
    try:
        cur = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    except ValueError:
        plan.changes.append("! .claude/settings.json is not valid JSON: kept as settings.json.bak")
        if not plan.dry:
            shutil.copy2(path, path.with_suffix(".json.bak"))
        cur = {}
    merged = dict(cur)
    perms = dict(merged.get("permissions") or {})
    for key, rules in (ours.get("permissions") or {}).items():
        perms[key] = list(dict.fromkeys(list(perms.get(key) or []) + rules))
    merged["permissions"] = perms
    if "statusLine" not in merged or "tacm.py" in json.dumps(merged.get("statusLine")):
        merged["statusLine"] = ours["statusLine"]
    hooks = dict(merged.get("hooks") or {})
    for event, entries in ours["hooks"].items():
        kept = []
        for entry in hooks.get(event) or []:
            inner = [h for h in entry.get("hooks", []) if not OUR_HOOKS.search(str(h.get("command", "")))]
            if inner:
                kept.append({**entry, "hooks": inner})
        hooks[event] = kept + entries
    merged["hooks"] = hooks
    plan.write(path, json.dumps(merged, indent=2, ensure_ascii=False) + "\n", ".claude/settings.json (merged)")


def merge_lines(space: Path, name: str, plan: Plan) -> None:
    ours = (TEMPLATE / name).read_text(encoding="utf-8").splitlines()
    path = space / name
    cur = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    missing = [l for l in ours if l.strip() and l not in cur]
    if missing:
        plan.write(path, "\n".join(cur + missing) + "\n", f"{name} (+{len(missing)} line(s))")


def merge_index(space: Path, plan: Plan) -> None:
    path = space / "index.md"
    if not path.exists():
        plan.copy(TEMPLATE / "index.md", path, "index.md")
        return
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return
    end = text.find("\n---", 3)
    fm, rest = text[3:end], text[end:]
    fm = re.sub(r'^tacm_version:.*$', f'tacm_version: "{VERSION}"', fm, flags=re.M)
    if not re.search(r"^language:", fm, re.M):
        fm = fm.rstrip("\n") + "\nlanguage: en           # language the agent speaks here"
    if not re.search(r"^diagrams:", fm, re.M):
        fm = fm.rstrip("\n") + "\ndiagrams: on-request   # always | on-request"
    new = "---" + fm.rstrip("\n") + rest
    if "builds/index.md" not in new:
        new = new.rstrip("\n") + "\n* [builds](builds/index.md) - Build: projects built on knowledge, here or in another repo.\n"
    plan.write(path, new, f"index.md (tacm_version {VERSION}, language, diagrams, builds)")


def merge_registry(space: Path, plan: Plan) -> None:
    path = space / "capabilities/index.md"
    if not path.exists():
        plan.copy(TEMPLATE / "capabilities/index.md", path, "capabilities/index.md")
        return
    text = path.read_text(encoding="utf-8")
    ours = (TEMPLATE / "capabilities/index.md").read_text(encoding="utf-8")
    lines = text.splitlines()
    for line in ours.splitlines():
        m = re.match(r"^\* \[([^\]]+)\]", line)
        if not m:
            continue
        name = m.group(1)
        idx = next((i for i, l in enumerate(lines) if l.startswith(f"* [{name}]")), None)
        if idx is not None:
            if name in ("shaping-tacm-spaces", "tacm.py"):
                lines[idx] = line          # TACM's own lines follow the framework
            continue
        section = ("## Skills" if "skills/" in line else "## Tools" if "tools/" in line
                   else "## Flows" if "flows/" in line else "## Agents")
        at = next((i for i, l in enumerate(lines) if l.strip() == section), None)
        if at is None:
            lines += ["", section]
            at = len(lines) - 1
        while at + 1 < len(lines) and lines[at + 1].startswith("* "):
            at += 1                         # append after the section's last entry
        lines.insert(at + 1, line)
    plan.write(path, "\n".join(lines) + "\n", "capabilities/index.md (TACM skills and tools)")


def cmd_upgrade(args) -> int:
    space = Path(args.folder).expanduser().resolve()
    if not (space / "index.md").exists() or not (space / ".claude").exists():
        say(f"✗ {space} does not look like a TACM space (no index.md or .claude/).")
        return 2
    plan = Plan(args.dry_run)
    for rel in MANAGED:
        plan.copy(TEMPLATE / rel, space / rel, rel)
    for rel in MANAGED_DIRS:
        plan.copy_dir(TEMPLATE / rel, space / rel, rel)
    for rel in CREATED_IF_MISSING:
        if not (space / rel).exists():
            plan.copy(TEMPLATE / rel, space / rel, rel)
    merge_claude_md(space, plan)
    merge_settings(space, plan)
    merge_lines(space, ".gitignore", plan)
    merge_lines(space, ".ignore", plan)
    merge_index(space, plan)
    merge_registry(space, plan)

    head = "Would change" if args.dry_run else "Changed"
    if not plan.changes:
        say(f"✓ {space.name} is already on TACM {VERSION}.")
        return 0
    say(f"{head} in {space}:")
    for c in plan.changes:
        say(f"  {c}")
    if not args.dry_run:
        say(f"\n✓ Upgraded to TACM {VERSION}. Your sources, work, knowledge, artifacts, builds and sessions were not touched.")
        tool = space / "capabilities/tools/tacm.py"
        subprocess.run([sys.executable, str(tool), "doctor"], check=False)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(prog="install.py", description=f"TACM {VERSION} installer")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("new", help="create a new space from the template")
    p.add_argument("folder")
    p.add_argument("--git", action="store_true", help="also run git init")
    p.set_defaults(fn=cmd_new)
    p = sub.add_parser("upgrade", help="upgrade the framework files of an existing space")
    p.add_argument("folder")
    p.add_argument("--dry-run", action="store_true", help="only show what would change")
    p.set_defaults(fn=cmd_upgrade)
    args = parser.parse_args()
    if not TEMPLATE.exists():
        say("✗ template/ not found next to install.py. Run it from a clone of the TACM repository.")
        return 2
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
