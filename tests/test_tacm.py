"""End-to-end tests of tacm.py and install.py on throw-away spaces. Standard library only.

    python3 -m unittest discover -s tests -v
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]

MAP = """# Knowledge map

| Node | Purpose | Reads from | Load when | Save |
|---|---|---|---|---|
| concepts | definitions of power electronics | sources | learning a topic | early |
| requirements | what the board must do | concepts | designing | matured |
| components | chosen parts | requirements | choosing parts | matured |
"""


def doc(type_: str, title: str, body: str, status: str = "stable", based_on: list[str] | None = None,
        supersedes: list[str] | None = None, at: str = "2026-10-01T10:00:00Z") -> str:
    lines = ["---", f"type: {type_}", f"title: {title}", f"status: {status}",
             f"accepted: {{ by: human:tester, at: {at} }}"]
    if based_on is not None:
        lines.append("based_on:")
        lines += [f"  - {{ path: {p} }}" for p in based_on]
    if supersedes:
        lines.append(f"supersedes: [{', '.join(supersedes)}]")
    lines += ["---", "", f"# {title}", "", body, ""]
    return "\n".join(lines)


class Space:
    """A configured space in a temp folder, built with install.py from template/."""

    def __init__(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="tacm-test-"))
        self.root = self.tmp / "space"
        run([sys.executable, str(REPO / "install.py"), "new", str(self.root)])
        idx = self.root / "index.md"
        idx.write_text(idx.read_text(encoding="utf-8")
                       .replace("profile: []", "profile: [chain, stream, verification]")
                       .replace("# Unconfigured TACM space", "# Test board"), encoding="utf-8")
        (self.root / "knowledge/index.md").write_text(MAP, encoding="utf-8")
        for node in ("concepts", "requirements", "components"):
            (self.root / f"knowledge/{node}").mkdir(parents=True, exist_ok=True)
            (self.root / f"knowledge/{node}/index.md").write_text("> map\n", encoding="utf-8")
        (self.root / "GUIDE.md").write_text("# Guide\n", encoding="utf-8")

    def write(self, rel: str, text: str) -> Path:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def tacm(self, *args: str, stdin: str | None = None) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(self.root / "capabilities/tools/tacm.py"), *args],
                              capture_output=True, text=True, encoding="utf-8", input=stdin)

    def close(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        raise AssertionError(f"{cmd} failed:\n{res.stdout}\n{res.stderr}")
    return res


class TacmTests(unittest.TestCase):
    def setUp(self):
        self.s = Space()
        s = self.s
        s.write("sources/papers/2026-09-01-mosfet-datasheet.md", "---\ntype: Source\n---\nRds(on) 1.2 mOhm\n")
        s.write("knowledge/concepts/rds-on.md", doc("Concept", "Rds(on)", "On-resistance sets conduction loss.",
                                                    based_on=["sources/papers/2026-09-01-mosfet-datasheet.md"]))
        s.write("knowledge/requirements/power.md", doc("Requirement", "Power stage", "40 A continuous per motor.",
                                                       based_on=["knowledge/concepts/rds-on.md"]))
        s.write("knowledge/components/mosfet.md", doc("Component", "MOSFET choice", "Two in parallel per phase.",
                                                      based_on=["knowledge/requirements/power.md"]))
        s.write("builds/board/BUILD.md", doc("Build", "Power board", "Schematic and BOM.",
                                             based_on=["knowledge/components/mosfet.md"]) .replace(
                                                 "status: stable", "status: stable\nlocation: here"))
        s.write("artifacts/summary.md", doc("Report", "Design summary", "One page.",
                                            based_on=["knowledge/requirements/power.md"]))
        files = ["knowledge/concepts/rds-on.md", "knowledge/requirements/power.md",
                 "knowledge/components/mosfet.md", "builds/board/BUILD.md", "artifacts/summary.md"]
        res = s.tacm("stamp", *[str(s.root / f) for f in files])
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def tearDown(self):
        self.s.close()

    def test_clean_space_has_nothing_to_review(self):
        res = self.s.tacm("check")
        self.assertEqual(res.returncode, 0, res.stdout)
        self.assertIn("0 file link(s) to review", res.stdout)

    def test_change_flags_direct_dependents_only(self):
        self.s.write("knowledge/requirements/power.md",
                     doc("Requirement", "Power stage", "45 A continuous per motor (6S).",
                         based_on=["knowledge/concepts/rds-on.md"]).replace(
                             "based_on:\n  - { path: knowledge/concepts/rds-on.md }",
                             (self.s.root / "knowledge/requirements/power.md").read_text(encoding="utf-8")
                             .split("based_on:\n")[1].split("\n---")[0].join(["based_on:\n", ""])))
        res = self.s.tacm("check", "--json")
        data = json.loads(res.stdout)
        flagged = sorted({e["src"] for e in data["issues"]["changed"]})
        self.assertEqual(flagged, ["artifacts/summary.md", "knowledge/components/mosfet.md"])
        self.assertEqual(res.returncode, 1)

    def test_ripple_reaches_the_build(self):
        p = self.s.root / "knowledge/requirements/power.md"
        p.write_text(p.read_text(encoding="utf-8").replace("40 A", "45 A"), encoding="utf-8")
        res = self.s.tacm("ripple")
        self.assertIn("✎ knowledge/requirements/power.md", res.stdout)
        self.assertIn("🔴 knowledge/components/mosfet.md", res.stdout)
        self.assertIn("⚪ builds/board/BUILD.md", res.stdout)

    def test_refuted_upstream(self):
        p = self.s.root / "knowledge/components/mosfet.md"
        p.write_text(p.read_text(encoding="utf-8").replace("status: stable", "status: refuted"), encoding="utf-8")
        data = json.loads(self.s.tacm("check", "--json").stdout)
        self.assertEqual([e["src"] for e in data["issues"]["refuted"]], ["builds/board/BUILD.md"])

    def test_scope_limits_check_to_a_build(self):
        p = self.s.root / "knowledge/components/mosfet.md"
        p.write_text(p.read_text(encoding="utf-8").replace("Two", "Three"), encoding="utf-8")
        res = self.s.tacm("check", "builds/board")
        self.assertIn("1 file link(s) to review in builds/board/", res.stdout)

    def test_superseded_source(self):
        self.s.write("sources/papers/2026-10-01-mosfet-datasheet-rev-b.md",
                     "---\ntype: Source\nsupersedes: [sources/papers/2026-09-01-mosfet-datasheet.md]\n---\nRev B\n")
        data = json.loads(self.s.tacm("check", "--json").stdout)
        self.assertEqual([e["src"] for e in data["issues"]["superseded"]], ["knowledge/concepts/rds-on.md"])

    def test_stream_folder_counts_newer_files(self):
        s = self.s
        s.write("knowledge/concepts/obs-1.md", doc("Note", "First", "a", at="2026-09-01T00:00:00Z"))
        s.write("knowledge/requirements/synthesis.md",
                doc("Synthesis", "Synthesis", "b", based_on=["knowledge/concepts/"], at="2026-10-05T00:00:00Z"))
        s.tacm("stamp", str(s.root / "knowledge/requirements/synthesis.md"))
        s.write("knowledge/concepts/obs-2.md", doc("Note", "Second", "c", at="2026-10-20T00:00:00Z"))
        data = json.loads(s.tacm("check", "--json").stdout)
        notes = [e["note"] for e in data["issues"]["changed"] if e["src"].endswith("synthesis.md")]
        self.assertEqual(notes, ["stream: 1 newer file(s)"])

    def test_broken_and_unstamped_links(self):
        self.s.write("knowledge/components/extra.md",
                     doc("Component", "Extra", "x", based_on=["knowledge/requirements/missing.md",
                                                              "knowledge/requirements/power.md"]))
        data = json.loads(self.s.tacm("check", "--json").stdout)
        self.assertEqual(len(data["issues"]["broken"]), 1)
        self.assertEqual(len(data["issues"]["unstamped"]), 1)

    def test_link_outside_the_map_is_reported(self):
        self.s.write("knowledge/concepts/bad.md", doc("Concept", "Bad", "x",
                                                      based_on=["knowledge/components/mosfet.md"]))
        data = json.loads(self.s.tacm("check", "--json").stdout)
        self.assertEqual(len(data["issues"]["outside_map"]), 1)

    def test_context_pack_follows_what_files_stand_on(self):
        res = self.s.tacm("context", "which mosfet do we use", "--paths")
        paths = res.stdout.split()
        self.assertEqual(paths[0], "knowledge/components/mosfet.md")
        self.assertIn("knowledge/requirements/power.md", paths)

    def test_status_counts_the_three_spheres(self):
        data = json.loads(self.s.tacm("status", "--json").stdout)
        self.assertEqual(data["know"]["files"], 3)
        self.assertEqual(data["build"]["builds"], ["board"])
        self.assertEqual(data["build"]["artifacts"], 1)
        self.assertEqual(data["explore"]["sources"], 1)

    def test_statusline_is_one_line_and_cached(self):
        out1 = self.s.tacm("statusline", stdin="{}").stdout
        out2 = self.s.tacm("statusline", stdin="{}").stdout
        self.assertEqual(out1, out2)
        self.assertEqual(len(out1.strip().splitlines()), 1)
        self.assertIn("Test board", out1)
        self.assertTrue((self.s.root / ".tacm/statusline.json").exists())

    def test_view_writes_a_self_contained_page(self):
        res = self.s.tacm("view")
        self.assertEqual(res.returncode, 0, res.stderr)
        page = (self.s.root / "space.html").read_text(encoding="utf-8")
        self.assertNotIn("/*TACM_DATA*/null", page)
        self.assertIn('"builds/board/BUILD.md"', page)
        self.assertNotIn("<script src", page)

    def test_receipt_reads_the_activity_log(self):
        hook = self.s.root / ".claude/hooks/activity.py"
        payload = json.dumps({"session_id": "s1", "tool_name": "Read",
                              "tool_input": {"file_path": str(self.s.root / "knowledge/requirements/power.md")}})
        subprocess.run([sys.executable, str(hook)], input=payload, text=True,
                       env={**os.environ, "CLAUDE_PROJECT_DIR": str(self.s.root)}, check=True)
        res = self.s.tacm("receipt")
        self.assertIn("Read    1 file(s)", res.stdout)

    def test_doctor_is_healthy(self):
        res = self.s.tacm("doctor")
        self.assertEqual(res.returncode, 0, res.stdout)

    def test_guard_blocks_knowledge_during_auto_flow(self):
        hook = self.s.root / ".claude/hooks/guard_knowledge.py"
        (self.s.root / "work/flows").mkdir(parents=True, exist_ok=True)
        (self.s.root / "work/flows/.auto-run").write_text("", encoding="utf-8")
        payload = json.dumps({"tool_input": {"file_path": str(self.s.root / "knowledge/concepts/x.md")}})
        res = subprocess.run([sys.executable, str(hook)], input=payload, text=True, capture_output=True,
                             env={**os.environ, "CLAUDE_PROJECT_DIR": str(self.s.root)})
        self.assertIn('"deny"', res.stdout)


class InstallTests(unittest.TestCase):
    def test_new_refuses_a_non_empty_folder(self):
        tmp = Path(tempfile.mkdtemp())
        (tmp / "x.txt").write_text("x")
        res = subprocess.run([sys.executable, str(REPO / "install.py"), "new", str(tmp)], capture_output=True, text=True)
        self.assertEqual(res.returncode, 2)
        shutil.rmtree(tmp)

    def test_upgrade_keeps_content_and_is_idempotent(self):
        s = Space()
        try:
            claude = s.root / "CLAUDE.md"
            claude.write_text(claude.read_text(encoding="utf-8").replace(
                "Not configured yet. If the user has not run it already, propose `/tacm setup`.",
                "MY SPACE BLOCK"), encoding="utf-8")
            note = s.write("knowledge/concepts/mine.md", doc("Concept", "Mine", "keep me"))
            settings = s.root / ".claude/settings.json"
            data = json.loads(settings.read_text(encoding="utf-8"))
            data["permissions"]["allow"] = ["Bash(ls:*)"]
            settings.write_text(json.dumps(data), encoding="utf-8")
            (s.root / "capabilities/tools/tacm.py").write_text("# old\n", encoding="utf-8")

            run([sys.executable, str(REPO / "install.py"), "upgrade", str(s.root)])
            self.assertIn("MY SPACE BLOCK", claude.read_text(encoding="utf-8"))
            self.assertIn("keep me", note.read_text(encoding="utf-8"))
            merged = json.loads(settings.read_text(encoding="utf-8"))
            self.assertEqual(merged["permissions"]["allow"], ["Bash(ls:*)"])
            self.assertEqual(len(merged["hooks"]["PreToolUse"]), 1)
            self.assertIn("VERSION", (s.root / "capabilities/tools/tacm.py").read_text(encoding="utf-8"))

            again = run([sys.executable, str(REPO / "install.py"), "upgrade", str(s.root)])
            self.assertIn("already on TACM", again.stdout)
        finally:
            s.close()


class ExampleTests(unittest.TestCase):
    """Every example space in the repository must be healthy and clean in its base state."""

    def test_examples_are_clean(self):
        for space in sorted((REPO / "examples").glob("*/space")):
            with self.subTest(example=space.parent.name):
                tool = space / "capabilities/tools/tacm.py"
                res = subprocess.run([sys.executable, str(tool), "check"], capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(res.returncode, 0, res.stdout)
                res = subprocess.run([sys.executable, str(tool), "doctor"], capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(res.returncode, 0, res.stdout)

    def test_examples_use_the_current_tool(self):
        current = (REPO / "template/capabilities/tools/tacm.py").read_bytes()
        for space in sorted((REPO / "examples").glob("*/space")):
            with self.subTest(example=space.parent.name):
                self.assertEqual((space / "capabilities/tools/tacm.py").read_bytes(), current)


    def test_stored_scenario_outputs_match_replays(self):
        sys.path.insert(0, str(REPO / "tests"))
        import expected
        for path, text in expected.outputs().items():
            with self.subTest(file=str(path.relative_to(REPO))):
                self.assertEqual(path.read_text(encoding="utf-8"), text)


if __name__ == "__main__":
    unittest.main()
