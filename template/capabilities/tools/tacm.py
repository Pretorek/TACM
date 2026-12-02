#!/usr/bin/env python3
"""TACM space tool: the deterministic half of TACM. Zero tokens, standard library only.

Python 3.9+. Run from anywhere; it always works on the space it lives in.

  Where are we
    status [--json]            the three spheres: Explore · Know · Build
    statusline                 one line for Claude Code's status bar (reads stdin, cached)
    view [--open]              writes space.html: the live map of the space

  What changed
    check [scope] [--json]     links that need review (scope: a path prefix, e.g. builds/app)
    ripple [path] [--depth N]  who is affected, as a tree (no path: every current change)
    affects <path|node>        who depends on a file, folder or node
    drafts                     knowledge files still in draft

  What to read
    context "<task>" [--budget N] [--paths]   the exact files a task needs, within a token budget

  Housekeeping
    stamp <file>...            record the current hashes on a file's review links
    map [--write]              mermaid diagram of the knowledge map
    receipt                    what the last session read and wrote
    doctor                     verify the structure of the space
    version

Detection is a script; judgement is the model's; decisions are the human's.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
import webbrowser
from datetime import datetime, timezone
from pathlib import Path

VERSION = "1.1.0"

ROOT = Path(__file__).resolve().parents[2]
KNOWLEDGE = ROOT / "knowledge"
MAP_FILE = KNOWLEDGE / "index.md"
STATE_DIR = ROOT / ".tacm"
VIEW_TEMPLATE = Path(__file__).resolve().parent / "tacm_view.html"

REVIEW_RELATIONS = ("based_on", "implements", "verifies")   # a change upstream triggers review
INFO_RELATIONS = ("supersedes", "relates_to")               # existence check only
ALL_RELATIONS = REVIEW_RELATIONS + INFO_RELATIONS

DEPENDENT_ZONES = ("knowledge", "artifacts", "builds")      # files here may stand on others
TEXT_SUFFIXES = {".md", ".txt", ".csv", ".json", ".yaml", ".yml", ".html"}
SKIP_DIRS = {"node_modules", ".git", ".venv", "venv", "dist", "build", "target", "__pycache__",
             ".next", ".cache", ".tacm", ".obsidian", ".claude", ".idea", ".vscode"}

MAP_START = "<!-- tacm:map:start -->"
MAP_END = "<!-- tacm:map:end -->"

LABELS = {
    "en": {"explore": "EXPLORE", "know": "KNOW", "build": "BUILD"},
    "pl": {"explore": "POZNAJ", "know": "WIEDZ", "build": "ZBUDUJ"},
    "de": {"explore": "ERKUNDEN", "know": "WISSEN", "build": "BAUEN"},
}

if hasattr(sys.stdout, "reconfigure"):          # emoji-safe output on Windows consoles
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (OSError, ValueError):
        pass


# ---------------------------------------------------------------- frontmatter

def split_frontmatter(text: str) -> tuple[list[str], str]:
    """Return (frontmatter lines, body). Empty list when the file has no frontmatter."""
    if not text.startswith("---"):
        return [], text
    lines = text.splitlines()
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], "\n".join(lines[i + 1:])
    return [], text


def _strip_comment(value: str) -> str:
    depth = 0
    for i, ch in enumerate(value):
        if ch in "{[":
            depth += 1
        elif ch in "}]":
            depth -= 1
        elif ch == "#" and depth == 0 and (i == 0 or value[i - 1] in " \t"):
            return value[:i].rstrip()
    return value.strip()


def _scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def _inline_map(value: str) -> dict:
    inner = value.strip()[1:-1]
    out = {}
    for part in inner.split(","):
        if ":" in part:
            k, v = part.split(":", 1)
            out[k.strip()] = _scalar(v)
    return out


def _inline_list(value: str) -> list:
    inner = value.strip()[1:-1].strip()
    return [_scalar(p) for p in inner.split(",") if p.strip()] if inner else []


def _value(value: str):
    if value.startswith("{"):
        return _inline_map(value)
    if value.startswith("["):
        return _inline_list(value)
    return _scalar(value)


def parse_frontmatter(lines: list[str]) -> dict:
    """Parse TACM frontmatter: scalars, inline {maps} and [lists], and the block style
    editors such as Obsidian write (nested maps, '- key: value' list items)."""
    data: dict = {}
    key = None      # current top-level key
    item = None     # current map inside a block list
    for raw in lines:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        top = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", raw)
        if top:
            key, item = top.group(1), None
            value = _strip_comment(top.group(2))
            data[key] = _value(value) if value else None    # None: a block follows
            continue
        if key is None:
            continue
        li = re.match(r"^\s*-\s*(.*)$", raw)
        if li:
            if not isinstance(data[key], list):
                data[key] = []
            value = _strip_comment(li.group(1))
            pair = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", value)
            if value.startswith("{"):
                item = None
                data[key].append(_inline_map(value))
            elif pair:
                item = {pair.group(1): _scalar(pair.group(2))}
                data[key].append(item)
            else:
                item = None
                data[key].append(_scalar(value))
            continue
        pair = re.match(r"^\s+([A-Za-z_][\w-]*):\s*(.*)$", raw)
        if pair:
            value = _scalar(_strip_comment(pair.group(2)))
            if item is not None:
                item[pair.group(1)] = value
            else:
                if not isinstance(data[key], dict):
                    data[key] = {}
                data[key][pair.group(1)] = value
    return {k: ([] if v is None else v) for k, v in data.items()}


_DOCS: dict = {}


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return ""


def read_doc(path: Path) -> tuple[dict, str]:
    """(frontmatter, body), memoised for one run."""
    key = str(path)
    if key not in _DOCS:
        fm, body = split_frontmatter(read_text(path))
        _DOCS[key] = (parse_frontmatter(fm), body)
    return _DOCS[key]


def links(meta: dict, relations=ALL_RELATIONS) -> list[tuple[str, str, str | None]]:
    """[(relation, target path, recorded hash or None)]."""
    out = []
    for rel_name in relations:
        entries = meta.get(rel_name) or []
        if not isinstance(entries, list):
            entries = [entries]
        for entry in entries:
            if isinstance(entry, dict) and entry.get("path"):
                out.append((rel_name, entry["path"], entry.get("hash") or None))
            elif isinstance(entry, str) and entry:
                out.append((rel_name, entry, None))
    return out


# ---------------------------------------------------------------- files and zones

def rel(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def by_parts(paths) -> list[Path]:
    """Case-sensitive order on every OS (Windows paths would otherwise compare case-insensitively)."""
    return sorted(paths, key=lambda p: p.parts)


def md_files(base: Path) -> list[Path]:
    """Markdown files under base, without index.md, skipping tool and dependency folders."""
    if not base.exists():
        return []
    if base.is_file():
        return [base]
    out = []
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        for name in filenames:
            if name.endswith(".md") and name != "index.md":
                out.append(Path(dirpath) / name)
    return by_parts(out)


def all_files(base: Path) -> list[Path]:
    if not base.exists():
        return []
    out = []
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        for name in filenames:
            if name in ("index.md", ".gitkeep", ".DS_Store"):
                continue
            out.append(Path(dirpath) / name)
    return by_parts(out)


def knowledge_files() -> list[Path]:
    return md_files(KNOWLEDGE)


def dependent_files() -> list[Path]:
    files = []
    for zone in DEPENDENT_ZONES:
        files += md_files(ROOT / zone)
    return files


def zone_of(rel_path: str) -> str:
    return Path(rel_path).parts[0] if Path(rel_path).parts else ""


def estimate_tokens(chars: int) -> int:
    return max(0, round(chars / 4))


def plural(n: int, one: str, many: str = "") -> str:
    return f"{n} {one if n == 1 else (many or one + 's')}"


def human_tokens(tokens: int) -> str:
    return f"{tokens / 1000:.1f}k" if tokens >= 1000 else str(tokens)


# ---------------------------------------------------------------- hashing

def body_hash(path: Path) -> str:
    """Hash of the body plus `status`: editing other metadata does not alarm dependents,
    but a change of content or of status (e.g. to refuted) does."""
    fm, body = split_frontmatter(read_text(path))
    status = parse_frontmatter(fm).get("status", "") if fm else ""
    norm = f"status:{status}\n" + "\n".join(line.rstrip() for line in body.strip().splitlines())
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:8]


def stamp_time(path: Path) -> str:
    """When a file entered knowledge: accepted.at, else generated.at, else ''."""
    meta, _ = read_doc(path)
    for key in ("accepted", "generated"):
        value = meta.get(key)
        if isinstance(value, dict) and value.get("at"):
            return value["at"]
    return ""


def stream_files(folder: Path) -> list[Path]:
    return md_files(folder)


def target_hash(path: Path) -> str:
    """A folder target is a stream: its hash covers every file in it, so a new observation changes it."""
    if path.is_dir():
        parts = [f"{rel(p)}:{body_hash(p)}" for p in stream_files(path)]
        return hashlib.sha256("\n".join(parts).encode("utf-8")).hexdigest()[:8]
    return body_hash(path)


# ---------------------------------------------------------------- the map and the space

def clean_cell(cell: str) -> str:
    cell = cell.strip().strip("`")
    m = re.match(r"^\[([^\]]+)\]\([^)]*\)$", cell)
    return (m.group(1) if m else cell).strip("`").strip()


def read_map() -> dict[str, dict]:
    """Rows of the first table whose header starts with 'Node'. {node: {purpose, reads_from, load_when, save}}."""
    if not MAP_FILE.exists():
        return {}
    nodes: dict[str, dict] = {}
    header = None
    for line in read_text(MAP_FILE).splitlines():
        if not line.strip().startswith("|"):
            if header is not None and nodes:
                break
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            if cells and cells[0].lower() == "node":
                header = [c.lower() for c in cells]
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        row = dict(zip(header, cells))
        name = clean_cell(row.get("node", ""))
        if not name:
            continue
        reads = row.get("reads from", "")
        nodes[name] = {
            "purpose": row.get("purpose", ""),
            "reads_from": [clean_cell(r) for r in reads.split(",") if clean_cell(r) not in ("", "-", "—")],
            "load_when": row.get("load when", ""),
            "save": row.get("save", ""),
        }
    return nodes


def node_of(rel_path: str, nodes: dict) -> str | None:
    """knowledge/<node>/... or knowledge/<object>/<node>/... (replication). sources/ counts as a node."""
    parts = Path(rel_path).parts
    if not parts:
        return None
    if parts[0] == "sources":
        return "sources"
    if parts[0] != "knowledge":
        return None
    for seg in parts[1:3]:
        if seg in nodes:
            return seg
    return None


def node_folder(rel_path: str, nodes: dict) -> str | None:
    """knowledge/<object>/<node> or knowledge/<node> for a knowledge file."""
    parts = Path(rel_path).parts
    if len(parts) < 2 or parts[0] != "knowledge":
        return None
    for i, seg in enumerate(parts[1:3], start=1):
        if seg in nodes:
            return "/".join(parts[: i + 1])
    return "/".join(parts[:2]) if len(parts) > 2 else None


def space_info() -> dict:
    """Name, profile and language from the root index.md."""
    index = ROOT / "index.md"
    meta, body = read_doc(index) if index.exists() else ({}, "")
    name = "TACM space"
    for line in body.splitlines():
        if line.startswith("# "):
            name = line[2:].strip()
            break
    profile = meta.get("profile") or []
    if isinstance(profile, str):
        profile = [profile] if profile else []
    return {
        "name": name,
        "profile": profile,
        "configured": bool(profile),
        "version": meta.get("tacm_version", ""),
        "language": str(meta.get("language") or "en").lower()[:2],
    }


def labels() -> dict:
    return LABELS.get(space_info()["language"], LABELS["en"])


# ---------------------------------------------------------------- the scan

REVIEW_KINDS = ("changed", "refuted", "superseded")


def superseded_targets() -> dict[str, str]:
    """{old path: newer file} from every `supersedes` in sources/ and in dependent zones."""
    out = {}
    for f in md_files(ROOT / "sources") + dependent_files():
        meta, _ = read_doc(f)
        for _r, target, _h in links(meta, ("supersedes",)):
            out[target.rstrip("/")] = rel(f)
    return out


def scan() -> dict:
    """Every link of every dependent file with its state. Pure detection, no judgement."""
    nodes = read_map()
    newer_version = superseded_targets()
    issues: dict[str, list] = {k: [] for k in
                               ("changed", "refuted", "superseded", "broken", "archived", "outside_map", "unstamped")}
    all_links = []

    for f in dependent_files():
        meta, _ = read_doc(f)
        src = rel(f)
        src_node = node_of(src, nodes)
        for relation, target, recorded in links(meta):
            entry = {"src": src, "rel": relation, "target": target.rstrip("/") if target.endswith("/") else target,
                     "folder": target.endswith("/"), "states": [], "note": ""}
            all_links.append(entry)
            tpath = ROOT / target
            if not tpath.exists():
                entry["states"].append("broken")
                issues["broken"].append(entry)
                continue
            if target.startswith("archive/") and relation != "supersedes":
                entry["states"].append("archived")
                issues["archived"].append(entry)
            tgt_node = node_of(target, nodes)
            if relation in REVIEW_RELATIONS and nodes and src_node and tgt_node and tgt_node != src_node \
                    and src_node != "sources" and tgt_node not in nodes.get(src_node, {}).get("reads_from", []):
                entry["states"].append("outside_map")
                entry["note"] = f"{src_node} → {tgt_node}"
                issues["outside_map"].append(entry)
            if relation not in REVIEW_RELATIONS:
                continue
            if target.rstrip("/") in newer_version:
                entry["states"].append("superseded")
                entry["note"] = f"newer: {newer_version[target.rstrip('/')]}"
                issues["superseded"].append(entry)
            if recorded is None:
                entry["states"].append("unstamped")
                issues["unstamped"].append(entry)
                continue
            if target_hash(tpath) == recorded:
                continue
            if tpath.is_dir():
                since = stamp_time(f)
                newer = [p for p in stream_files(tpath) if since and stamp_time(p) > since]
                entry["note"] = f"stream: {len(newer)} newer file(s)" if newer else "stream: files changed"
            if tpath.is_file() and read_doc(tpath)[0].get("status") == "refuted":
                entry["states"].append("refuted")
                issues["refuted"].append(entry)
            else:
                entry["states"].append("changed")
                issues["changed"].append(entry)

    flagged: dict[str, list] = {}
    for kind in REVIEW_KINDS:
        for e in issues[kind]:
            flagged.setdefault(e["src"], []).append(e)
    return {"nodes": nodes, "issues": issues, "links": all_links, "flagged": flagged}


def needs_review(entry: dict) -> bool:
    return any(s in REVIEW_KINDS for s in entry["states"])


# ---------------------------------------------------------------- check

def cmd_check(args) -> int:
    result = scan()
    scope = (args.scope or "").rstrip("/")
    issues = {k: [e for e in v if not scope or e["src"].startswith(scope)] for k, v in result["issues"].items()}
    to_review = len({(e["src"], e["target"]) for k in REVIEW_KINDS for e in issues[k]})

    if args.json:
        print(json.dumps({"to_review": to_review, "issues": issues}, ensure_ascii=False, indent=2))
        return 1 if (to_review or issues["broken"]) else 0

    def line(e, suffix=""):
        tail = f"/" if e["folder"] else ""
        note = f"  ({e['note']})" if e["note"] else ""
        return f"- {e['src']} --{e['rel']}--> {e['target']}{tail}{suffix or note}"

    sections = [
        ("Needs review: upstream changed", issues["changed"], None),
        ("Needs review: upstream refuted", issues["refuted"], "  (refuted)"),
        ("Needs review: upstream has a newer version", issues["superseded"], None),
        ("Broken links", issues["broken"], None),
        ("Links into archive/", issues["archived"], None),
        ("Links the map does not allow", issues["outside_map"], None),
        ("Links without a hash (run stamp after accepting)", issues["unstamped"], None),
    ]
    print(f"TACM check: {to_review} file link(s) to review" + (f" in {scope}/" if scope else ""))
    for title, items, suffix in sections:
        if items:
            print(f"\n## {title} ({len(items)})")
            for e in items:
                print(line(e, suffix or ""))
    if to_review:
        print("\nSee who is affected: python3 capabilities/tools/tacm.py ripple")
    return 1 if (to_review or issues["broken"]) else 0


# ---------------------------------------------------------------- ripple and affects

def reverse_links(result: dict) -> dict[str, list]:
    """{target: [link entries whose target it is]} for review relations."""
    rev: dict[str, list] = {}
    for e in result["links"]:
        if e["rel"] in REVIEW_RELATIONS:
            rev.setdefault(e["target"], []).append(e)
    return rev


def dependents_of(target: str, rev: dict) -> list[dict]:
    """Direct dependents of a file or folder, including streams that contain the file."""
    out = list(rev.get(target, []))
    parts = Path(target).parts
    for i in range(1, len(parts)):
        folder = "/".join(parts[:i])
        for e in rev.get(folder, []):
            if e["folder"]:
                out.append(e)
    seen, unique = set(), []
    for e in out:
        if e["src"] not in seen:
            seen.add(e["src"])
            unique.append(e)
    return unique


def status_of(path: str) -> str:
    p = ROOT / path
    if p.is_file():
        return str(read_doc(p)[0].get("status") or "")
    return ""


def ripple_tree(root: str, rev: dict, depth: int) -> list[str]:
    lines: list[str] = []
    seen = {root}

    def walk(target: str, prefix: str, level: int):
        children = [e for e in dependents_of(target, rev) if e["src"] not in seen]
        seen.update(e["src"] for e in children)          # every file appears once per tree
        for i, e in enumerate(children):
            last = i == len(children) - 1
            mark = "🔴" if needs_review(e) else "⚪"
            st = status_of(e["src"])
            extra = f" · {st}" if st and st != "stable" else ""
            lines.append(f"{prefix}{'└─' if last else '├─'} {mark} {e['src']}  ({e['rel']}{extra})")
            if level < depth:
                walk(e["src"], prefix + ("   " if last else "│  "), level + 1)

    walk(root, " ", 1)
    return lines


def cmd_ripple(args) -> int:
    result = scan()
    rev = reverse_links(result)
    if args.path:
        roots = [args.path.rstrip("/")]
    else:
        roots = []
        for kind in REVIEW_KINDS:
            for e in result["issues"][kind]:
                if e["target"] not in roots:
                    roots.append(e["target"])
    if not roots:
        print("No ripples: nothing upstream changed since the last review.")
        return 0
    for r in roots:
        kinds = {k for k in REVIEW_KINDS for e in result["issues"][k] if e["target"] == r}
        why = ("refuted" if "refuted" in kinds or status_of(r) == "refuted"
               else "has a newer version" if kinds == {"superseded"}
               else "stream: new files" if (ROOT / r).is_dir() else "changed")
        print(f"✎ {r}{'/' if (ROOT / r).is_dir() else ''}  ({why})")
        tree = ripple_tree(r, rev, args.depth)
        print("\n".join(tree) if tree else "   (nothing stands on it)")
        print()
    print("🔴 review now · ⚪ follows if the parent changes after its review")
    return 0


def cmd_affects(args) -> int:
    nodes = read_map()
    target = args.target.rstrip("/")
    if target in nodes:
        readers = [n for n, row in nodes.items() if target in row["reads_from"]]
        print(f"Node '{target}' is read by: {', '.join(readers) or 'nothing'}")
        return 0
    hits = []
    for f in dependent_files():
        meta, _ = read_doc(f)
        for relation, t, _h in links(meta):
            if t.rstrip("/") == target or (target.startswith(t.rstrip("/") + "/") and (ROOT / t).is_dir()):
                hits.append(f"- {rel(f)} ({relation})")
    print(f"{target} is used by {len(hits)} file(s)")
    if hits:
        print("\n".join(hits))
    return 0


# ---------------------------------------------------------------- context packs

STOPWORDS = set("""
the and for with from that this what when where which into about over under your our are was were will would
have has had not but all any can how why who its it's let lets make need want use using there their them then than
oraz jest jak czy dla przez przy nad pod ten tej tym tego które który która jakie jaki co to że się nie na do od po za
the a an of in on to is be we i my me you
""".split())


def terms_of(text: str) -> list[str]:
    words = re.findall(r"[^\W_]+", text.lower())
    return [w for w in words if len(w) >= 3 and w not in STOPWORDS]


def stem(word: str) -> str:
    return word[:5] if len(word) > 5 else word


def score_doc(path: Path, query: set[str], node_terms: set[str]) -> float:
    meta, body = read_doc(path)
    head = " ".join([rel(path).replace("/", " ").replace("-", " "), str(meta.get("title", "")), str(meta.get("type", ""))])
    desc = str(meta.get("description", ""))
    head_t = {stem(w) for w in terms_of(head)}
    desc_t = {stem(w) for w in terms_of(desc)}
    body_counts: dict[str, int] = {}
    for w in terms_of(body):
        s = stem(w)
        body_counts[s] = body_counts.get(s, 0) + 1
    score = 0.0
    for q in query:
        if q in head_t:
            score += 3
        if q in desc_t:
            score += 2
        score += min(body_counts.get(q, 0), 3) / 3
        if q in node_terms:
            score += 0.5
    return score


def cmd_context(args) -> int:
    nodes = read_map()
    result = scan()
    files = knowledge_files() + md_files(ROOT / "builds")
    query = {stem(w) for w in terms_of(args.task)}
    explicit = [p for p in (args.task.split() if args.task else []) if (ROOT / p).is_file()]
    if not files:
        print("Knowledge is empty: nothing to load yet.")
        return 0

    node_terms: dict[str, set] = {n: {stem(w) for w in terms_of(n + " " + r["purpose"] + " " + r["load_when"])}
                                  for n, r in nodes.items()}
    scored = []
    for f in files:
        n = node_of(rel(f), nodes) or ""
        s = score_doc(f, query, node_terms.get(n, set()))
        if rel(f) in explicit:
            s += 100
        if s > 0.9:
            scored.append((s, rel(f)))
    scored.sort(key=lambda x: (-x[0], x[1]))
    seeds, per_folder = [], {}
    for _s, p in scored:                       # variety: at most two matches per folder
        folder = str(Path(p).parent)
        if per_folder.get(folder, 0) < 2:
            seeds.append(p)
            per_folder[folder] = per_folder.get(folder, 0) + 1
        if len(seeds) == 6:
            break

    # expand upstream: what the seeds stand on (two levels), newest files of followed streams
    pack: list[tuple[str, str]] = [(p, "match") for p in seeds]
    in_pack = set(seeds)
    frontier = list(seeds)
    for _level in range(2):
        nxt = []
        for p in frontier:
            meta, _ = read_doc(ROOT / p)
            for relation, target, _h in links(meta, REVIEW_RELATIONS):
                t = target.rstrip("/")
                tpath = ROOT / t
                if not tpath.exists() or t.startswith("sources/") or t.startswith("archive/"):
                    continue
                candidates = [rel(x) for x in sorted(stream_files(tpath), key=stamp_time)[-2:]] if tpath.is_dir() else [t]
                for c in candidates:
                    if c not in in_pack:
                        in_pack.add(c)
                        pack.append((c, f"{p.split('/')[-1]} stands on it"))
                        nxt.append(c)
        frontier = nxt

    total_tokens = sum(estimate_tokens(len(read_text(f))) for f in files)
    loaded, spent, left_out = [], 0, []
    for p, why in pack:
        t = estimate_tokens(len(read_text(ROOT / p)))
        if (spent + t <= args.budget and len(loaded) < args.max) or not loaded:
            loaded.append((p, why, t))
            spent += t
        else:
            left_out.append(p)

    if args.paths:
        print("\n".join(p for p, _w, _t in loaded))
        return 0
    if not loaded:
        print(f'📦 Context pack: "{args.task}"\n   No knowledge matches. Work from sources, or ask the user.')
        return 0
    share = f"{100 * spent / total_tokens:.0f}%" if total_tokens else "-"
    print(f'📦 Context pack: "{args.task}"')
    print(f"   {len(loaded)} file(s) · ~{human_tokens(spent)} tokens · {share} of knowledge (~{human_tokens(total_tokens)})")
    warnings = []
    for p, why, t in loaded:
        st = status_of(p)
        mark = ""
        if p in result["flagged"]:
            mark = " ⚠️ needs review"
            warnings.append(p)
        elif st in ("draft", "review", "refuted"):
            mark = f" · {st}"
        print(f"   - {p}  ({why}, ~{human_tokens(t)}){mark}")
    if left_out:
        print(f"   Left out (budget or --max): {', '.join(left_out)}")
    if warnings:
        print("   Treat files marked ⚠️ as uncertain until reviewed.")
    return 0


# ---------------------------------------------------------------- status and statusline

def plan_now() -> int:
    plan = ROOT / "work" / "plan.md"
    if not plan.exists():
        return 0
    count, inside = 0, False
    for line in read_text(plan).splitlines():
        if line.startswith("## "):
            inside = line[3:].strip().lower() in ("now", "teraz", "jetzt")
            continue
        if inside and re.match(r"^\s*-\s*\[\s\]", line):
            count += 1
    return count


def builds() -> list[dict]:
    out = []
    base = ROOT / "builds"
    if not base.exists():
        return out
    for manifest in by_parts(base.glob("*/BUILD.md")):
        meta, _ = read_doc(manifest)
        out.append({"name": manifest.parent.name, "path": rel(manifest),
                    "title": meta.get("title") or manifest.parent.name,
                    "location": meta.get("location") or "here"})
    return out


def compute_status() -> dict:
    result = scan()
    k_files = knowledge_files()
    counts = {"stable": 0, "draft": 0, "review": 0, "refuted": 0}
    for f in k_files:
        st = str(read_doc(f)[0].get("status") or "stable")
        counts[st] = counts.get(st, 0) + 1
    analyses = []
    work = ROOT / "work"
    if work.exists():
        for a in by_parts(work.glob("*/_analysis.md")):
            analyses.append(str(read_doc(a)[0].get("status") or "active"))
    flagged = result["flagged"]
    blds = builds()
    flagged_builds = sorted({p.split("/")[1] for p in flagged if p.startswith("builds/")})
    artifacts = md_files(ROOT / "artifacts")
    return {
        "space": space_info(),
        "explore": {"sources": len(all_files(ROOT / "sources")),
                    "analyses_active": analyses.count("active"),
                    "plan_now": plan_now()},
        "know": {"files": len(k_files), "nodes": len(result["nodes"]),
                 "to_review": len([p for p in flagged if p.startswith("knowledge/")]),
                 "drafts": counts.get("draft", 0), "refuted": counts.get("refuted", 0),
                 "broken": len(result["issues"]["broken"])},
        "build": {"artifacts": len(artifacts), "builds": [b["name"] for b in blds],
                  "flagged": len([p for p in flagged if not p.startswith("knowledge/")]),
                  "flagged_builds": flagged_builds},
    }


def cmd_status(args) -> int:
    s = compute_status()
    if args.json:
        print(json.dumps(s, ensure_ascii=False, indent=2))
        return 0
    L = LABELS["en"]
    sp, ex, kn, bd = s["space"], s["explore"], s["know"], s["build"]
    if not sp["configured"]:
        print("📍 Unconfigured TACM space: run /tacm setup")
        return 0
    k_extra = "".join([f" · ⚠️ {kn['to_review']} to review" if kn["to_review"] else "",
                       f" · 📝 {plural(kn['drafts'], 'draft')}" if kn["drafts"] else "",
                       f" · ✖ {kn['refuted']} refuted" if kn["refuted"] else ""])
    b_list = f" · builds: {', '.join(bd['builds'])}" if bd["builds"] else " · no builds yet"
    b_flag = f" · 🔗 {bd['flagged']} affected by changes" if bd["flagged"] else ""
    print(f"📍 {sp['name']}  [{', '.join(sp['profile'])}]")
    print(f"   ├ {L['explore']:<8} {plural(ex['sources'], 'source')} · {plural(ex['analyses_active'], 'analysis', 'analyses')} active · {plural(ex['plan_now'], 'task')} in Now")
    print(f"   ├ {L['know']:<8} {plural(kn['files'], 'file')} in {plural(kn['nodes'], 'node')}{k_extra}")
    print(f"   └ {L['build']:<8} {plural(bd['artifacts'], 'artifact')}{b_list}{b_flag}")
    return 0


def signature() -> str:
    """Cheap fingerprint of the space: file count and newest mtime in the watched zones."""
    newest, count = 0.0, 0
    for zone in ("sources", "work", "knowledge", "artifacts", "builds"):
        base = ROOT / zone
        if not base.exists():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
            for name in filenames:
                try:
                    m = os.stat(os.path.join(dirpath, name)).st_mtime
                except OSError:
                    continue
                count += 1
                newest = max(newest, m)
    idx = ROOT / "index.md"
    if idx.exists():
        newest = max(newest, idx.stat().st_mtime)
    return f"{count}:{newest:.3f}"


def cmd_statusline(_args) -> int:
    try:
        if not sys.stdin.isatty():
            sys.stdin.read()
    except (OSError, ValueError):
        pass
    cache = STATE_DIR / "statusline.json"
    sig = signature()
    s = None
    try:
        cached = json.loads(cache.read_text(encoding="utf-8"))
        if cached.get("sig") == sig and cached.get("v") == VERSION:
            s = cached["status"]
    except (OSError, ValueError, KeyError):
        pass
    if s is None:
        s = compute_status()
        try:
            STATE_DIR.mkdir(exist_ok=True)
            cache.write_text(json.dumps({"sig": sig, "v": VERSION, "status": s}), encoding="utf-8")
        except OSError:
            pass

    B, D, R, A, O, T, Z = "\033[1m", "\033[2m", "\033[31m", "\033[33m", "\033[38;5;173m", "\033[36m", "\033[0m"
    sp = s["space"]
    if not sp["configured"]:
        print(f"{O}◆{Z} {B}TACM{Z} {D}· not configured · type /tacm setup{Z}")
        return 0
    L = LABELS.get(sp["language"], LABELS["en"])
    ex, kn, bd = s["explore"], s["know"], s["build"]
    know = f"{D}{L['know']}{Z} {kn['files']}"
    if kn["to_review"]:
        know += f" {R}⚠{kn['to_review']}{Z}"
    if kn["drafts"]:
        know += f" {A}✎{kn['drafts']}{Z}"
    build = f"{D}{L['build']}{Z} {bd['artifacts'] + len(bd['builds'])}"
    if bd["flagged"]:
        build += f" {R}🔗{bd['flagged']}{Z}"
    explore = f"{D}{L['explore']}{Z} {ex['sources']}"
    if ex["plan_now"]:
        explore += f" {T}▸{ex['plan_now']}{Z}"
    print(f"{O}◆{Z} {B}{sp['name']}{Z} {D}│{Z} {explore} {D}·{Z} {know} {D}·{Z} {build}")
    return 0


# ---------------------------------------------------------------- the live map

def layers(nodes: dict) -> dict[str, int]:
    """Longest-path depth of every node from sources (1 = reads only sources)."""
    depth: dict[str, int] = {}

    def d(n: str, stack: tuple = ()) -> int:
        if n in depth:
            return depth[n]
        if n in stack or n not in nodes:
            return 0
        ups = [u for u in nodes[n]["reads_from"] if u in nodes]
        depth[n] = 1 + max((d(u, stack + (n,)) for u in ups), default=0)
        return depth[n]

    for n in nodes:
        d(n)
    return depth


def view_data() -> dict:
    nodes = read_map()
    result = scan()
    flagged = result["flagged"]
    depth = layers(nodes)
    max_layer = max(depth.values(), default=1)
    newer_version = superseded_targets()
    groups: dict[str, dict] = {}
    items = []

    def add_group(gid, column, label, kind, order, layer=0, sub=""):
        if gid not in groups:
            groups[gid] = {"id": gid, "column": column, "label": label, "kind": kind,
                           "order": order, "layer": layer, "sub": sub, "count": 0}
        return groups[gid]

    def add_item(path: Path, gid: str, kind: str):
        p = rel(path)
        meta, _ = read_doc(path) if path.suffix == ".md" else ({}, "")
        status = str(meta.get("status") or "")
        groups[gid]["count"] += 1
        items.append({
            "id": p, "group": gid, "kind": kind,
            "title": str(meta.get("title") or path.stem),
            "status": status or ("stable" if kind == "knowledge" else ""),
            "type": str(meta.get("type") or ""),
            "description": str(meta.get("description") or ""),
            "flagged": [{"target": e["target"], "why": [s for s in e["states"] if s in REVIEW_KINDS][0]}
                        for e in flagged.get(p, [])],
            "superseded_by": newer_version.get(p, ""),
        })

    # EXPLORE: sources grouped by folder (at most 5 shown per folder); work analyses
    hidden_in: dict[str, str] = {}
    flagged_targets = {e["target"] for es in flagged.values() for e in es}
    for f in all_files(ROOT / "sources"):
        p = rel(f)
        gid = Path(p).parent.as_posix()
        add_group(gid, "explore", gid[len("sources/"):] if gid != "sources" else "sources", "sources", 0)
        g = groups[gid]
        if g["count"] < 5 or p in flagged_targets:
            add_item(f, gid, "source")
        else:
            g["count"] += 1
            g["hidden"] = g.get("hidden", 0) + 1
            hidden_in[p] = gid
    work = ROOT / "work"
    if work.exists():
        for a in by_parts(work.glob("*/_analysis.md")):
            add_group("work", "explore", "work · analyses", "work", 1)
            meta, _ = read_doc(a)
            groups["work"]["count"] += 1
            items.append({"id": rel(a.parent), "group": "work", "kind": "work",
                          "title": a.parent.name.replace("-", " "),
                          "status": str(meta.get("status") or "active"),
                          "type": "Analysis", "description": str(meta.get("goal") or ""), "flagged": [],
                          "superseded_by": "",
                          "href": rel(a)})
            for target in meta.get("about") or []:
                if isinstance(target, str):
                    result["links"].append({"src": rel(a.parent), "rel": "about", "target": target.rstrip("/"),
                                            "folder": target.endswith("/"), "states": [], "note": ""})

    # KNOW: one group per node folder, placed in the layer of its node
    for f in knowledge_files():
        p = rel(f)
        folder = node_folder(p, nodes) or "knowledge"
        node = node_of(p, nodes) or folder.split("/")[-1]
        obj = folder.split("/")[1] if folder.count("/") == 2 else ""
        layer = depth.get(node, 1)
        add_group(folder, "know", node, "knowledge", layer, layer=layer, sub=obj)
        add_item(f, folder, "knowledge")

    # BUILD: artifacts and builds
    for f in md_files(ROOT / "artifacts"):
        add_group("artifacts", "build", "artifacts", "artifact", 0)
        add_item(f, "artifacts", "artifact")
    for b in builds():
        gid = f"builds/{b['name']}"
        add_group(gid, "build", b["name"], "build", 1, sub=b["location"] if b["location"] != "here" else "")
        for f in md_files(ROOT / "builds" / b["name"]):
            add_item(f, gid, "build")

    edges = []
    ids = {i["id"] for i in items} | set(groups)
    for e in result["links"]:
        if e["src"] not in ids:
            continue
        tgt = hidden_in.get(e["target"], e["target"])
        if tgt not in ids:
            continue
        edges.append({"from": tgt, "to": e["src"], "rel": e["rel"], "flagged": needs_review(e)})

    for it in items:
        it.setdefault("href", it["id"])
    st = compute_status()
    return {
        "space": st["space"], "status": st, "labels": labels(), "layers": max_layer,
        "nodes": {n: {"purpose": r["purpose"], "layer": depth.get(n, 1)} for n, r in nodes.items()},
        "groups": sorted(groups.values(), key=lambda g: (g["column"], g["layer"], g["order"], g["sub"], g["label"])),
        "items": items, "edges": edges,
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M"), "version": VERSION,
    }


def cmd_view(args) -> int:
    if not VIEW_TEMPLATE.exists():
        print(f"missing template: {rel(VIEW_TEMPLATE)}")
        return 2
    data = json.dumps(view_data(), ensure_ascii=False).replace("</", "<\\/")
    page = read_text(VIEW_TEMPLATE).replace("/*TACM_DATA*/null", data)
    out = ROOT / args.out
    out.write_text(page, encoding="utf-8")
    print(f"live map written to {rel(out)}")
    if args.open:
        webbrowser.open(out.resolve().as_uri())
    return 0


# ---------------------------------------------------------------- receipt

def cmd_receipt(_args) -> int:
    log_dir = STATE_DIR / "activity"
    logs = sorted(log_dir.glob("*.jsonl"), key=lambda p: p.stat().st_mtime) if log_dir.exists() else []
    if not logs:
        print("🧾 No session activity recorded yet (the activity hook writes .tacm/activity/).")
        return 0
    reads: dict[str, int] = {}
    writes: dict[str, set] = {}
    for line in read_text(logs[-1]).splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        p = ev.get("path", "")
        if not p or p.startswith(".."):
            continue
        if ev.get("tool") == "Read":
            reads[p] = max(reads.get(p, 0), int(ev.get("bytes") or 0))
        else:
            writes.setdefault(zone_of(p) or "other", set()).add(p)
    space_chars = 0
    for zone in ("sources", "work", "knowledge", "artifacts", "builds", "sessions"):
        for f in all_files(ROOT / zone):
            if f.suffix in TEXT_SUFFIXES:
                try:
                    space_chars += f.stat().st_size
                except OSError:
                    pass
    read_tokens = estimate_tokens(sum(reads.values()))
    space_tokens = estimate_tokens(space_chars)
    share = f" · {100 * read_tokens / space_tokens:.0f}% of the space (~{human_tokens(space_tokens)})" if space_tokens else ""
    st = compute_status()
    order = ["knowledge", "work", "sources", "artifacts", "builds", "sessions"]
    written = " │ ".join(f"{z} {len(writes[z])}" for z in order + sorted(set(writes) - set(order)) if z in writes)
    print("🧾 Session receipt")
    print(f"   Read    {len(reads)} file(s) · ~{human_tokens(read_tokens)} tokens{share}")
    print(f"   Wrote   {written or 'nothing'}")
    print(f"   Graph   ⚠️ {st['know']['to_review'] + st['build']['flagged']} to review · 📝 {st['know']['drafts']} draft(s) · "
          f"{st['know']['files']} knowledge file(s)")
    print("   Detection by script: 0 tokens.")
    return 0


# ---------------------------------------------------------------- stamp, map, drafts

def stamp_file(path: Path) -> int:
    text = read_text(path)
    fm, body = split_frontmatter(text)
    if not fm:
        print(f"skip {rel(path)}: no frontmatter")
        return 0
    meta = parse_frontmatter(fm)
    out, skip, count = [], False, 0
    for line in fm:
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            skip = False
            if m.group(1) in REVIEW_RELATIONS:
                key = m.group(1)
                entries = [t for (_r, t, _h) in links(meta, (key,))]
                if not entries:
                    out.append(f"{key}: []")
                    continue
                out.append(f"{key}:")
                for target in entries:
                    tpath = ROOT / target
                    h = target_hash(tpath) if tpath.exists() else "missing"
                    out.append(f"  - {{ path: {target}, hash: {h} }}")
                    count += 1
                skip = True
                continue
        elif skip and (line[:1].isspace() or line.startswith("-")):
            continue
        out.append(line)
    if not body.endswith("\n"):
        body += "\n"
    path.write_text("---\n" + "\n".join(out) + "\n---\n" + body, encoding="utf-8")
    _DOCS.pop(str(path), None)
    print(f"stamped {rel(path)}: {count} link(s)")
    return count


def cmd_stamp(args) -> int:
    for name in args.files:
        p = (Path.cwd() / name).resolve()
        if not p.exists():
            p = (ROOT / name).resolve()
        if not p.exists():
            print(f"not found: {name}")
            return 2
        stamp_file(p)
    return 0


def mermaid(nodes: dict) -> str:
    def nid(name: str) -> str:
        return re.sub(r"\W", "_", name)
    lines = ["```mermaid", "graph LR"]
    for name in nodes:
        lines.append(f"  {nid(name)}[{name}]")
    for name, row in nodes.items():
        for src in row["reads_from"]:
            if src == "sources" and "sources" not in nodes:
                lines.append("  sources[(sources)]")
            lines.append(f"  {nid(src)} --> {nid(name)}")
    lines.append("```")
    seen, out = set(), []
    for line in lines:          # sources may be declared once per reader
        if line in seen and line.strip().startswith("sources["):
            continue
        seen.add(line)
        out.append(line)
    return "\n".join(out)


def cmd_map(args) -> int:
    nodes = read_map()
    if not nodes:
        print("No nodes in knowledge/index.md yet (table header must start with 'Node'). Run /tacm setup.")
        return 2
    diagram = mermaid(nodes)
    if not args.write:
        print(diagram)
        return 0
    text = read_text(MAP_FILE)
    block = f"{MAP_START}\n<!-- generated by tacm.py map --write; do not edit -->\n{diagram}\n{MAP_END}"
    if MAP_START in text and MAP_END in text:
        text = re.sub(re.escape(MAP_START) + r".*?" + re.escape(MAP_END), lambda _m: block, text, flags=re.S)
    else:
        text = text.rstrip("\n") + "\n\n" + block + "\n"
    MAP_FILE.write_text(text, encoding="utf-8")
    print(f"diagram written to {rel(MAP_FILE)}")
    return 0


def cmd_drafts(_args) -> int:
    rows = []
    for f in knowledge_files():
        meta, _ = read_doc(f)
        if meta.get("status") == "draft":
            gen = meta.get("generated") if isinstance(meta.get("generated"), dict) else {}
            rows.append((gen.get("at", "?"), rel(f)))
    rows.sort()
    print(f"{len(rows)} draft(s) in knowledge/")
    for at, path in rows:
        print(f"- {path}  (since {at})")
    return 0


# ---------------------------------------------------------------- doctor

def cmd_doctor(_args) -> int:
    problems, notes = [], []

    def ok(cond: bool, good: str, bad: str):
        (notes if cond else problems).append(good if cond else bad)

    info = space_info()
    for zone in ("sources", "work", "knowledge", "artifacts"):
        ok((ROOT / zone / "index.md").exists(), f"{zone}/index.md", f"{zone}/index.md is missing")
    ok((ROOT / "CLAUDE.md").exists(), "CLAUDE.md", "CLAUDE.md is missing")
    ok((ROOT / ".claude" / "settings.json").exists(), ".claude/settings.json", ".claude/settings.json is missing")
    ok(bool(info["version"]), f"tacm_version {info['version']}", "index.md has no tacm_version")
    if info["configured"]:
        nodes = read_map()
        ok(bool(nodes), f"{len(nodes)} node(s) in the map", "the knowledge map has no nodes")
        for n, row in nodes.items():
            ok("/" not in n, f"node '{n}' is a bare name", f"node '{n}' must be a bare name (no '/')")
            for r in row["reads_from"]:
                ok(r == "sources" or r in nodes, f"{n} reads from {r}", f"node '{n}' reads from unknown '{r}'")
            found = list(KNOWLEDGE.glob(f"{n}/index.md")) + list(KNOWLEDGE.glob(f"*/{n}/index.md"))
            ok(bool(found), f"folder for '{n}'", f"node '{n}' has no folder with index.md")
        ok((ROOT / "GUIDE.md").exists(), "GUIDE.md", "GUIDE.md is missing (written by /tacm setup)")
        broken = scan()["issues"]["broken"]
        ok(not broken, "no broken links", f"{len(broken)} broken link(s): run tacm.py check")
    else:
        notes.append("not configured yet: /tacm setup")
    for b in builds():
        if b["location"] != "here":
            loc = (ROOT / b["location"]).resolve()
            ok(loc.exists(), f"build '{b['name']}' → {b['location']}", f"build '{b['name']}': location {b['location']} not found")
    print(f"TACM doctor · {info['name']} · tool {VERSION}")
    print(f"  ✓ {len(notes)} check(s) passed")
    for p in problems:
        print(f"  ✗ {p}")
    print("Healthy." if not problems else f"{len(problems)} problem(s).")
    return 1 if problems else 0


def cmd_version(_args) -> int:
    print(f"tacm.py {VERSION} · space format {space_info()['version'] or '?'}")
    return 0


# ---------------------------------------------------------------- main

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tacm.py", description="TACM space tool: zero-token detection for a TACM space.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("status", help="the three spheres: Explore · Know · Build")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_status)
    sub.add_parser("statusline", help="one line for Claude Code's status bar").set_defaults(fn=cmd_statusline)
    p = sub.add_parser("view", help="write space.html, the live map")
    p.add_argument("--open", action="store_true", help="open it in the browser")
    p.add_argument("--out", default="space.html")
    p.set_defaults(fn=cmd_view)

    p = sub.add_parser("check", help="links that need review")
    p.add_argument("scope", nargs="?", default="", help="only dependents under this path, e.g. builds/app")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_check)
    p = sub.add_parser("ripple", help="who is affected by a change, as a tree")
    p.add_argument("path", nargs="?", default="")
    p.add_argument("--depth", type=int, default=4)
    p.set_defaults(fn=cmd_ripple)
    p = sub.add_parser("affects", help="who depends on a file, folder or node")
    p.add_argument("target")
    p.set_defaults(fn=cmd_affects)
    sub.add_parser("drafts", help="knowledge files in draft").set_defaults(fn=cmd_drafts)

    p = sub.add_parser("context", help="the exact files a task needs")
    p.add_argument("task", help='the task in words, or file paths')
    p.add_argument("--budget", type=int, default=8000, help="token budget (default 8000)")
    p.add_argument("--max", type=int, default=10, help="most files in the pack (default 10)")
    p.add_argument("--paths", action="store_true", help="print only the paths")
    p.set_defaults(fn=cmd_context)

    p = sub.add_parser("stamp", help="record current hashes on a file's review links")
    p.add_argument("files", nargs="+")
    p.set_defaults(fn=cmd_stamp)
    p = sub.add_parser("map", help="mermaid diagram of knowledge/index.md")
    p.add_argument("--write", action="store_true", help="write the diagram into knowledge/index.md")
    p.set_defaults(fn=cmd_map)
    sub.add_parser("receipt", help="what the last session read and wrote").set_defaults(fn=cmd_receipt)
    sub.add_parser("doctor", help="verify the structure of the space").set_defaults(fn=cmd_doctor)
    sub.add_parser("version", help="tool and space format version").set_defaults(fn=cmd_version)

    args = parser.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
