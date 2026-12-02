#!/usr/bin/env python3
"""Replays the story of this example on a fresh copy of its space.

    python3 scenarios/play.py <act> [--resolved] [target-dir]

Each act is an overlay: `apply/` is the event, `resolve/` is the space after the review.
Earlier acts are applied together with their review, so you see only the flags of the act
you chose; --resolved also applies its review and the check comes back clean.
Python 3.9+, standard library only; works on macOS, Linux and Windows.
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPACE = HERE.parent / "space"
ACTS = sorted((d for d in HERE.iterdir() if d.is_dir() and d.name.startswith("act")), key=lambda d: d.name)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def title(act: Path) -> str:
    return act.name.split("-", 1)[1].replace("-", " ")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("act", type=int, choices=range(1, len(ACTS) + 1), help="; ".join(
        f"{i} = {title(a)}" for i, a in enumerate(ACTS, 1)))
    parser.add_argument("--resolved", action="store_true", help="also apply the review of this act")
    parser.add_argument("target", nargs="?", help="where to put the replayed space (default: a temp folder)")
    args = parser.parse_intermixed_args()

    target = Path(args.target).expanduser().resolve() if args.target else Path(tempfile.mkdtemp()) / HERE.parent.name
    if target.exists() and any(target.iterdir()):
        if not (target / "index.md").exists():
            print(f"{target} exists and is not a TACM space; choose another folder.")
            return 2
        shutil.rmtree(target)               # a previous replay
    shutil.copytree(SPACE, target, ignore=shutil.ignore_patterns(".tacm", "space.html"))

    for i, act in enumerate(ACTS[: args.act], 1):
        shutil.copytree(act / "apply", target, dirs_exist_ok=True)
        if i < args.act or args.resolved:
            shutil.copytree(act / "resolve", target, dirs_exist_ok=True)

    act = ACTS[args.act - 1]
    print(f"Space: {target}")
    print(f"Act {args.act}: {title(act)}{' (after review)' if args.resolved else ''}\n")
    sys.stdout.flush()
    tool = [sys.executable, str(target / "capabilities/tools/tacm.py")]
    flagged = subprocess.run(tool + ["check"]).returncode != 0
    if flagged:
        print()
        sys.stdout.flush()
        subprocess.run(tool + ["ripple"])
    print(f"\nLive map: python3 {target / 'capabilities/tools/tacm.py'} view --open")
    return 0


if __name__ == "__main__":
    sys.exit(main())
