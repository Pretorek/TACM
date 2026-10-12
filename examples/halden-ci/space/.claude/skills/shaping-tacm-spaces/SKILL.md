---
name: shaping-tacm-spaces
description: This skill sets up and reshapes TACM spaces (Total Adaptive Context Methodology) - interviews the user briefly, designs knowledge nodes, the map, profile, capabilities and flows, and writes the user's GUIDE.md. Use it for /tacm setup, /tacm change, /tacm flow, or whenever the user wants to change how this space is organised.
---

# Shaping TACM spaces

Contents: Mode setup (steps 1–8) · Mode change · Mode flow

You know TACM completely and you shape spaces with it. The user knows their work; you
turn that into a structure the orchestrator can run every day. Short interview, full
proposal, one preview, then build.

References (read when needed):
- [methodology.md](references/methodology.md) — the whole method: zones, nodes, map, relations, blocks, impact, orchestrator. Read it before any mode if it is not in context.
- [profiles.md](references/profiles.md) — starter maps for 8 profiles and how to compose a new one.
- [flows.md](references/flows.md) — flow layout, templates, HITL, triggers, checklist.
- [guide-template.md](references/guide-template.md) — template of `GUIDE.md`.
- `assets/obsidian/app.json` — optional Obsidian preset (markdown links, archive hidden).

Modes: **setup** · **change** · **flow**.

---

## Mode: setup

Copy this checklist into your reply and tick it as you go:

```
- [ ] 1. Interview (3 questions + at most 1)
- [ ] 2. Research the context (with permission)
- [ ] 3. Design the space
- [ ] 4. Preview → [Accept] [Change]
- [ ] 5. Build
- [ ] 6. Generate map diagram, run check
- [ ] 7. Write GUIDE.md
- [ ] 8. Verify
```

### 1. Interview

Ask in the user's language, one message, with hints so answering is easy:

1. **What will you do here?** Offer 3–4 hints from `profiles.md` that fit what you know
   ("e.g. analyse several systems for one client · watch competitors · build one app · research a topic").
2. **One-off or long-term?** One matter for a few weeks, or a space that lives for years?
3. **Your role and company?** ("Senior BSA at <company>", "independent researcher", "accountant in a small firm")

After the answers you may ask **one** more question: the one whose answer changes the
design the most. Use it also for feasibility: if the work needs access the user may not
have (a code repository, a database, a Jira project, a paid source), ask about it here.

### 2. Research the context

Ask once: "May I look up <company / field> on the web to tailor the space?" On yes, search
briefly: what the company does, its domain vocabulary, regulations that apply, typical
systems. Use it for node names, the glossary seed and the first plan. On no, continue
without it.

### 3. Design the space

Decide, using `methodology.md` and `profiles.md`:
- **Profile**: blocks (`chain`, `replication`, `stream`, `verification`) and the closest profile name.
- **Nodes**: 4–9 to start, in the user's vocabulary. For each: purpose, reads from, load when,
  save (`early` for scaffolding the rest builds on, `matured` for target knowledge).
- **Capabilities**: which skills, agents, connectors (MCP) and tools fit. Name what exists;
  for what is missing, propose it as a later step, do not invent it.
- **First plan**: 3–5 tasks in Now / Next, concrete to their work.
- **Feasibility**: what is blocked and what the user must request.
- Long-term spaces get replication or stream where they fit; one-off spaces stay lean
  (fewer nodes, no flows).

### 4. Preview

Show one compact preview and ask `[Accept] [Change]`:

```
Profile: Portfolio [chain, replication]
Nodes:
  domain (shared)    glossary, regulations          ← sources          early
  processes (per app) how work flows                ← domain           matured
  ...
Map: <mermaid>
Capabilities: <skills / connectors / tools, one line each>
First plan: Now: … · Next: …
Blocked until: <access requests>
Obsidian: no   (optional viewer for browsing the space; say "yes" to add its settings)
```

On "Change", adjust and preview again. Build nothing before "Accept".

### 5. Build

Write, in this order:
1. `index.md` — set `profile:`, the space name as title, one line per zone.
2. `CLAUDE.md` — replace only the block between `<!-- tacm:space:start -->` and
   `<!-- tacm:space:end -->` with: what this space is for (2–3 sentences), the user's role,
   profile, language of work, what the orchestrator should pay special attention to.
3. `knowledge/index.md` — the map table (columns exactly: Node | Purpose | Reads from | Load when | Save;
   bare node names; replication is expressed by folders `knowledge/shared/<node>/` and `knowledge/<object>/<node>/`).
4. For each node: `knowledge/<node>/index.md` with the pointer line
   `> Relations and when to load: [knowledge map](../index.md)` (adjust `../` to depth).
5. `capabilities/index.md` — add chosen connectors and tools; `capabilities/connectors/<name>.md` for each connector.
6. `work/plan.md` — the first plan.
7. Seed knowledge only if research gave solid facts for an `early` node, as `status: draft`.
8. Obsidian "yes" only: copy `assets/obsidian/app.json` to `.obsidian/app.json` and create
   `sources/attachments/` with an `index.md` line in `sources/index.md`.

### 6. Generate and check

Run `python3 capabilities/tools/tacm.py map --write` and `python3 capabilities/tools/tacm.py check`.

### 7. Write GUIDE.md

Follow `guide-template.md`, in the user's language, about this space only.

### 8. Verify

- [ ] `index.md` has `tacm_version: "1.0"` and a non-empty `profile`.
- [ ] Every node in the map has a folder with `index.md` (in replication: under `shared/` or each object folder);
      every folder in `knowledge/` is a mapped node or an object folder (`shared/`, `<object>/`) holding mapped nodes.
- [ ] The `Node` column holds bare names only (no `/`).
- [ ] Every `Reads from` names a node in the map or `sources`.
- [ ] `tacm.py check` reports no broken links.
- [ ] `CLAUDE.md` changed only between the space markers.
- [ ] `GUIDE.md` exists and every `<…>` is filled.
- [ ] Obsidian chosen → `.obsidian/app.json` exists and `GUIDE.md` has the Obsidian section; not chosen → neither.

If any item fails, fix it (name the failed item) and run the list again. Then tell the
user in two lines how to start: `/start`, and where the guide is.

---

## Mode: change

The user wants to reshape the space: a missing node, a block from another profile, a new
connector, a renamed node, a split or merge.

1. Read `index.md`, `knowledge/index.md`, `capabilities/index.md`.
2. Understand the need in one or two questions at most. Check `profiles.md`: often the
   missing piece is a block or node another profile already has.
3. Propose the change as a diff of the map and the folders, plus its consequences:
   files to move (mirror into `archive/` if retired), links to fix, `profile:` update.
4. Ask `[Accept] [Change]`.
5. Apply: folders, map, node indexes, moved files, fixed links, registry, `profile:`.
6. Run `tacm.py map --write` and `tacm.py check`; offer to review what it flags.
7. Update `GUIDE.md` sections that changed.
8. Run the setup verification list (step 8).

Changes always stay within TACM: five zones, one map, one-direction relations,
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
