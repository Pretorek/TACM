---
name: shaping-tacm-spaces
description: This skill sets up and reshapes TACM spaces (Total Adaptive Context Methodology) - interviews the user briefly, designs knowledge nodes, the map, profile, tools and skills, flows and builds, and writes the user's GUIDE.md. Use it for /tacm setup, /tacm change, /tacm flow, /tacm build, or whenever the user wants to change how this space is organised.
---

# Shaping TACM spaces

Contents: Mode setup (steps 1–9) · Mode change · Mode flow · Mode build

You know TACM completely and you shape spaces with it. The user knows what they want to
learn, research, watch or build; you turn that into a structure the orchestrator runs every
day. The folders are always the same; what you design is the knowledge inside them. Short
interview, full proposal, one preview, then build.

References (read when needed):
- [methodology.md](references/methodology.md) — the whole method. Read it before any mode if it is not in context.
- [profiles.md](references/profiles.md) — starter maps for common kinds of work and how to compose a new one.
- [capabilities.md](references/capabilities.md) — tools, skills and connectors worth proposing, and how to add them.
- [flows.md](references/flows.md) — flow layout, templates, HITL, triggers, checklist.
- [guide-template.md](references/guide-template.md) — template of `GUIDE.md`.
- `assets/obsidian/app.json` — optional Obsidian preset (markdown links, archive hidden).

---

## Mode: setup

Copy this checklist into your reply and tick it as you go:

```
- [ ] 1. Interview (3 questions + at most 1)
- [ ] 2. Research the context (with permission)
- [ ] 3. Tools: what is here, what would help
- [ ] 4. Design the space
- [ ] 5. Preview → [Accept] [Change]
- [ ] 6. Build
- [ ] 7. Generate map, live map, check
- [ ] 8. Write GUIDE.md
- [ ] 9. Verify (tacm.py doctor)
```

### 1. Interview

Open with one sentence on what TACM gives them (any topic; the space remembers, connects and
keeps knowledge true; they just talk). Then ask, in the user's language, one message, with
hints so answering is easy:

1. **What will you do here?** Anything goes. Offer 3–4 hints that fit what you know, e.g.
   "learn organic chemistry and make a revision site · research a drone power board and
   build it · follow AI agent videos and keep what matters · observe my son's progress".
2. **One-off or long-term?** A matter of weeks, or a space that lives for years?
3. **Who are you here?** Role and context ("student", "hardware hobbyist", "BSA at <company>", "parent").

After the answers you may ask **one** more question: the one whose answer changes the
design the most (often: "will you build something from this knowledge, and what?" or
"where does your material come from?"). Use it also for access the work needs (a repository,
a database, a paid source).

Infer the language of work from the answers and confirm it in the preview.

### 2. Research the context

Ask once: "May I look up <field / company> on the web to tailor the space?" On yes, search
briefly: vocabulary, typical sources, standards or regulations, common pitfalls. Use it for
node names, a glossary seed and the first plan. On no, continue without it.

### 3. Tools: what is here, what would help

1. List what you can actually use right now: the tools and MCP servers in your own tool
   list, the skills you can see, and CLIs found with `command -v` (e.g. `yt-dlp`, `gh`, `pandoc`).
2. From [capabilities.md](references/capabilities.md), pick what fits this kind of work:
   at most 5 proposals, each with why and how to add it. Mark each: ✅ available · ➕ to add.
3. Never install anything yourself during setup; the preview lists it, the user decides.

### 4. Design the space

Decide, using `methodology.md` and `profiles.md`:
- **Profile**: blocks (`chain`, `replication`, `stream`, `verification`) and the closest profile.
- **Nodes**: 4–9 to start, in the user's vocabulary. For each: purpose, reads from, load when,
  save (`early` for scaffolding the rest builds on, `matured` for target knowledge).
- **Sources layout**: the kinds of material they will bring (`web`, `video`, `papers`, `notes`…).
- **Build**: none, later, or a first build (name, here or another repository). Building is optional.
- **Diagrams**: `always` (a mermaid diagram at the end of every round) or `on-request`.
  Propose `always` for learning and research, `on-request` otherwise.
- **First plan**: 3–5 concrete tasks in Now / Next.
- Long-term spaces get `stream` or `replication` where they fit; one-off spaces stay lean.

### 5. Preview

Show one compact preview and ask `[Accept] [Change]`:

```
Space: <name> · language: <language> · profile: <Profile> [chain, stream]

Explore  sources/ web · video · papers · notes
Know     nodes:
           concepts       definitions and models          ← sources      early
           ...
         map: <mermaid>
Build    <none yet | builds/<name>/ here | ../<repo> (another repository)>

Tools    ✅ web search · ✅ mermaid diagrams · ➕ yt-dlp (video transcripts): brew install yt-dlp
Diagrams after every round: <yes / on request>
First plan  Now: … · Next: …
Obsidian: no   (optional viewer; say "yes" to add its settings)
```

On "Change", adjust and preview again. Build nothing before "Accept".

### 6. Build

Write, in this order:
1. `index.md` — the space name as title; frontmatter `tacm_version: "1.1"`, `profile:`,
   `language:` (ISO code, e.g. `pl`, `en`), `diagrams:`; one line per zone.
2. `CLAUDE.md` — replace only the block between `<!-- tacm:space:start -->` and
   `<!-- tacm:space:end -->`: what this space is for (2–3 sentences), the user's role, profile,
   language, what the orchestrator should pay special attention to.
3. `knowledge/index.md` — the map table (columns exactly: Node | Purpose | Reads from | Load when | Save;
   bare node names; replication through folders `knowledge/shared/<node>/` and `knowledge/<object>/<node>/`).
4. For each node: `knowledge/<node>/index.md` with the pointer line
   `> Relations and when to load: [knowledge map](../index.md)` (adjust `../` to depth).
5. `sources/<kind>/` folders with one line each in `sources/index.md`.
6. `capabilities/index.md` — add chosen tools and connectors (only what is available);
   `capabilities/connectors/<name>.md` for each connector. Tools still to add → `work/plan.md` > Next.
7. `work/plan.md` — the first plan.
8. A build chosen now → run Mode build.
9. Seed knowledge only if research gave solid facts for an `early` node, as `status: draft`.
10. Obsidian "yes" only: copy `assets/obsidian/app.json` to `.obsidian/app.json` and create
    `sources/attachments/` with a line in `sources/index.md`.

### 7. Generate and check

Run `python3 capabilities/tools/tacm.py map --write`, `tacm.py check` and `tacm.py view`.

### 8. Write GUIDE.md

Follow `guide-template.md`, in the user's language, about this space only.

### 9. Verify

Run `python3 capabilities/tools/tacm.py doctor`, then check by eye:
- [ ] `CLAUDE.md` changed only between the space markers.
- [ ] `GUIDE.md` exists and every `<…>` is filled.
- [ ] Every proposed tool is either in the registry (available) or in the plan (to add).
- [ ] Obsidian chosen → `.obsidian/app.json` exists and `GUIDE.md` has the Obsidian section; not chosen → neither.

If doctor reports a problem or an item fails, fix it (name it) and run the list again.
Then tell the user in three lines: type `/start`, just talk, the guide is `GUIDE.md` and the
live map is `space.html`.

---

## Mode: change

The user wants to reshape the space: a missing node, a block from another profile, a new
tool or connector, a renamed node, a split or merge.

1. Read `index.md`, `knowledge/index.md`, `capabilities/index.md`.
2. Understand the need in one or two questions at most. Check `profiles.md`: often the
   missing piece is a block or node another profile already has.
3. Propose the change as a diff of the map and the folders, plus its consequences:
   files to move (mirror into `archive/` if retired), links to fix, `profile:` update.
4. Ask `[Accept] [Change]`.
5. Apply: folders, map, node indexes, moved files, fixed links, registry, `profile:`.
6. Run `tacm.py map --write`, `tacm.py check`, `tacm.py view`; offer to review what check flags.
7. Update `GUIDE.md` sections that changed.
8. Run `tacm.py doctor`.

Changes always stay within TACM: the same zones, one map, one-direction relations,
ask-before-write. If the user asks for something that breaks these, say which principle
it breaks and offer the closest TACM way.

---

## Mode: flow

1. Ask: what goes in, what comes out, how often, where they want to look before it goes on.
2. Design with `flows.md`: stages, gates, HITL (start with `every` for a new flow),
   trigger, permissions, `reads_knowledge`.
3. Preview the stage list (one line each: Input → Output, Gate) and permissions → `[Accept] [Change]`.
4. Write `FLOW.md` and stage `CONTEXT.md` files; register in `capabilities/flows/index.md`.
5. Run the checklist in `flows.md`; fix and re-run until it passes.
6. Offer a first run: `/flow run <name>`.

---

## Mode: build

Use the `building-from-knowledge` skill: it asks what to build and where (here in
`builds/<name>/` or another repository), writes `BUILD.md` with the knowledge it stands on,
and links the other repository back to this space.
