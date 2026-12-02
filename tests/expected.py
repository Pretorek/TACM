"""Replays every example act and compares (or rewrites) the stored outputs.

    python3 tests/expected.py           # compare; exit 1 on any difference
    python3 tests/expected.py --write   # rewrite the stored outputs after a deliberate change

Stored per act: check-after-apply.txt, ripple-after-apply.txt, check-after-resolve.txt.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def replay(player: Path, act: int, resolved: bool, target: Path) -> None:
    args = [sys.executable, str(player), str(act)] + (["--resolved"] if resolved else []) + [str(target)]
    subprocess.run(args, check=True, capture_output=True)


def tool(space: Path, *args: str) -> str:
    res = subprocess.run([sys.executable, str(space / "capabilities/tools/tacm.py"), *args],
                         capture_output=True, text=True, encoding="utf-8")
    return res.stdout


def outputs() -> dict[Path, str]:
    out: dict[Path, str] = {}
    for player in sorted(REPO.glob("examples/*/scenarios/play.py")):
        acts = sorted((d for d in player.parent.iterdir() if d.is_dir() and d.name.startswith("act")), key=lambda d: d.name)
        for i, act in enumerate(acts, start=1):
            with tempfile.TemporaryDirectory() as tmp:
                space = Path(tmp) / "space"
                replay(player, i, False, space)
                out[act / "check-after-apply.txt"] = tool(space, "check")
                out[act / "ripple-after-apply.txt"] = tool(space, "ripple")
            with tempfile.TemporaryDirectory() as tmp:
                space = Path(tmp) / "space"
                replay(player, i, True, space)
                out[act / "check-after-resolve.txt"] = tool(space, "check")
    return out


def main() -> int:
    write = "--write" in sys.argv
    bad = 0
    for path, text in outputs().items():
        stored = path.read_text(encoding="utf-8") if path.exists() else None
        if stored == text:
            continue
        if write:
            path.write_text(text, encoding="utf-8")
            print(f"written  {path.relative_to(REPO)}")
        else:
            bad += 1
            print(f"differs  {path.relative_to(REPO)}")
    if not write:
        print("stored outputs match the replays" if not bad else f"{bad} stored output(s) differ: run with --write if intended")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
