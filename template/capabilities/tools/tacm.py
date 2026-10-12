#!/usr/bin/env python3
"""TACM space tool: impact analysis, map diagram and draft tracking.

Python 3.9+, standard library only. Run from anywhere inside a space:

    python3 capabilities/tools/tacm.py check            # what needs review
    python3 capabilities/tools/tacm.py stamp <file>...  # record current hashes on a file's links
    python3 capabilities/tools/tacm.py affects <path>   # who depends on this file or node
    python3 capabilities/tools/tacm.py map [--write]    # mermaid diagram of the knowledge map
    python3 capabilities/tools/tacm.py drafts           # knowledge files still in draft

Detection is deterministic and costs zero tokens. The agent decides what to do with it.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KNOWLEDGE = ROOT / "knowledge"
MAP_FILE = KNOWLEDGE / "index.md"

REVIEW_RELATIONS = ("based_on", "implements", "verifies")   # a change upstream triggers review
INFO_RELATIONS = ("supersedes", "relates_to")               # existence check only
ALL_RELATIONS = REVIEW_RELATIONS + INFO_RELATIONS

MAP_START = "<!-- tacm:map:start -->"
MAP_END = "<!-- tacm:map:end -->"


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


def read_doc(path: Path) -> tuple[dict, str]:
    fm, body = split_frontmatter(path.read_text(encoding="utf-8"))
    return parse_frontmatter(fm), body


def links(meta: dict, relations=ALL_RELATIONS) -> list[tuple[str, str, str | None]]:
    """[(relation, target path, recorded hash or None)]."""
    out = []
    for rel in relations:
        for entry in meta.get(rel) or []:
            if isinstance(entry, dict) and entry.get("path"):
                out.append((rel, entry["path"], entry.get("hash") or None))
            elif isinstance(entry, str) and entry:
                out.append((rel, entry, None))
    return out


# ---------------------------------------------------------------- hashing

def body_hash(path: Path) -> str:
    """Hash of the body plus `status`: editing other metadata does not alarm dependents,
    but a change of content or of status (e.g. to refuted) does."""
    fm, body = split_frontmatter(path.read_text(encoding="utf-8"))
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
    return sorted(p for p in folder.rglob("*.md") if p.name != "index.md")


def target_hash(path: Path) -> str:
    """A folder target is a stream: its hash covers every file in it, so a new observation changes it."""
    if path.is_dir():
        parts = [f"{p.relative_to(ROOT).as_posix()}:{body_hash(p)}" for p in stream_files(path)]
        return hashlib.sha256("\n".join(parts).encode("utf-8")).hexdigest()[:8]
    return body_hash(path)


# ---------------------------------------------------------------- the map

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
    for line in MAP_FILE.read_text(encoding="utf-8").splitlines():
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


# ---------------------------------------------------------------- commands

def knowledge_files() -> list[Path]:
    if not KNOWLEDGE.exists():
        return []
    return sorted(p for p in KNOWLEDGE.rglob("*.md") if p.name != "index.md")


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def superseded_targets() -> dict[str, str]:
    """{old path: newer file} from every `supersedes` in knowledge/ and in sources/ frontmatter."""
    out = {}
    files = knowledge_files() + sorted((ROOT / "sources").rglob("*.md")) if (ROOT / "sources").exists() else knowledge_files()
    for f in files:
        meta, _ = read_doc(f)
        for _r, target, _h in links(meta, ("supersedes",)):
            out[target.rstrip("/")] = rel(f)
    return out


def cmd_check(_args) -> int:
    nodes = read_map()
    newer_version = superseded_targets()
    changed, refuted, superseded, unstamped, broken, archived, outside_map = [], [], [], [], [], [], []

    for f in knowledge_files():
        meta, _ = read_doc(f)
        src_node = node_of(rel(f), nodes)
        for relation, target, recorded in links(meta):
            tpath = ROOT / target
            if not tpath.exists():
                broken.append(f"{rel(f)} --{relation}--> {target}")
                continue
            if target.startswith("archive/") and relation != "supersedes":
                archived.append(f"{rel(f)} --{relation}--> {target}")
            tgt_node = node_of(target, nodes)
            if relation in REVIEW_RELATIONS and nodes and src_node and tgt_node and tgt_node != src_node \
                    and tgt_node not in nodes.get(src_node, {}).get("reads_from", []):
                outside_map.append(f"{rel(f)} ({src_node}) --{relation}--> {target} ({tgt_node})")
            if relation not in REVIEW_RELATIONS:
                continue
            if target.rstrip("/") in newer_version:
                superseded.append(f"{rel(f)} --{relation}--> {target}  (newer: {newer_version[target.rstrip('/')]})")
            if recorded is None:
                unstamped.append(f"{rel(f)} --{relation}--> {target}")
                continue
            current = target_hash(tpath)
            if current == recorded:
                continue
            note = ""
            if tpath.is_dir():
                since = stamp_time(f)
                newer = [p for p in stream_files(tpath) if since and stamp_time(p) > since]
                note = f"  (stream: {len(newer)} newer file(s))" if newer else "  (stream: files changed)"
            if tpath.is_file() and read_doc(tpath)[0].get("status") == "refuted":
                refuted.append(f"{rel(f)} --{relation}--> {target}  (refuted)")
            else:
                changed.append(f"{rel(f)} --{relation}--> {target}{note}")

    sections = [
        ("Needs review: upstream changed", changed),
        ("Needs review: upstream refuted", refuted),
        ("Needs review: upstream has a newer version", superseded),
        ("Broken links", broken),
        ("Links into archive/", archived),
        ("Links the map does not allow", outside_map),
        ("Links without a hash (run stamp after accepting)", unstamped),
    ]
    to_review = len(changed) + len(refuted) + len(superseded)
    print(f"TACM check: {to_review} file link(s) to review")
    for title, items in sections:
        if items:
            print(f"\n## {title} ({len(items)})")
            for item in items:
                print(f"- {item}")
    return 1 if (to_review or broken) else 0


def stamp_file(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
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
                entries = [(t, None) for (r, t, _h) in links(meta, (key,))]
                if not entries:
                    out.append(f"{key}: []")
                    continue
                out.append(f"{key}:")
                for target, _ in entries:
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


def cmd_affects(args) -> int:
    nodes = read_map()
    target = args.target.rstrip("/")
    if target in nodes:
        readers = [n for n, row in nodes.items() if target in row["reads_from"]]
        print(f"Node '{target}' is read by: {', '.join(readers) or 'nothing'}")
        return 0
    hits = []
    for f in knowledge_files():
        meta, _ = read_doc(f)
        for relation, t, _h in links(meta):
            if t.rstrip("/") == target or (target.startswith(t.rstrip("/") + "/") and (ROOT / t).is_dir()):
                hits.append(f"- {rel(f)} ({relation})")
    print(f"{target} is used by {len(hits)} file(s)")
    print("\n".join(hits))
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
    text = MAP_FILE.read_text(encoding="utf-8")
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


def main() -> int:
    parser = argparse.ArgumentParser(description="TACM space tool")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="report links that need review").set_defaults(fn=cmd_check)
    p = sub.add_parser("stamp", help="record current hashes on a file's review links")
    p.add_argument("files", nargs="+")
    p.set_defaults(fn=cmd_stamp)
    p = sub.add_parser("affects", help="who depends on a file, folder or node")
    p.add_argument("target")
    p.set_defaults(fn=cmd_affects)
    p = sub.add_parser("map", help="mermaid diagram of knowledge/index.md")
    p.add_argument("--write", action="store_true", help="write the diagram into knowledge/index.md")
    p.set_defaults(fn=cmd_map)
    sub.add_parser("drafts", help="list knowledge files in draft").set_defaults(fn=cmd_drafts)
    args = parser.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
