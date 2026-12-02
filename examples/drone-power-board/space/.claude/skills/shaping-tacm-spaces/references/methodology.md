# TACM methodology (v1.1)

Contents
1. Idea: Explore → Know → Build
2. Zones and system files
3. Session continuity
4. Knowledge: nodes, map, files, relations
5. Building blocks and profiles
6. Impact: check and ripple
7. Context packs
8. Builds
9. Seeing the space: status, status line, live map, receipt
10. The orchestrator: how work flows
11. Capabilities
12. Archive
13. Principles

---

## 1. Idea: Explore → Know → Build

A TACM space is a folder in which a person and an AI agent work together on one area:
a subject to learn, a field to research, a market or a channel to follow, a product to
build, a life to observe. The person works as in a chat; the space keeps what matters.

Three spheres, always in the same folders:
- **Explore** (`sources/`, `work/`): material comes in as received; topics are grilled in rounds.
- **Know** (`knowledge/`): what was accepted, as a graph whose files say what they stand on.
- **Build** (`artifacts/`, `builds/`): what is made from knowledge, from a one-page report to a
  whole application, in this folder or in another repository. Building is optional.

Three ideas carry everything:
- **Structure is the interface.** Plain markdown in known places. Any human can open, read
  and edit it; the agent reads exactly what the task needs.
- **Knowledge knows when it stops being true.** Files say what they stand on, with a hash of
  what they saw. When something changes, a script (zero tokens) knows what to review, all the
  way to what was built on it.
- **The human decides, the agent proposes.** Nothing is written without a question, and
  nothing becomes knowledge without acceptance.

## 2. Zones and system files

| Zone | Sphere | Role | Test |
|---|---|---|---|
| `sources/` | Explore | material as received | someone else's material? |
| `work/` | Explore | analyses in rounds, the plan | still changing? |
| `knowledge/` | Know | accepted knowledge in nodes | settled truth that stays? |
| `artifacts/` | Build | finished outputs | to hand over or show? |
| `builds/` | Build | projects built on knowledge | part of something we make? |
| `archive/` | — | outdated files, path mirrored | no longer valid? |

System files: `CLAUDE.md` (orchestrator), `index.md` (space map; frontmatter `tacm_version`,
`profile`, `language`, `diagrams`), `GUIDE.md` (for the user, in their language), `NOTES.md`
(durable notes), `sessions/` (session notes + `_brief.md`), `capabilities/` (registry, tools,
connectors, flows), `space.html` (live map, generated), `.tacm/` (local state: status cache,
activity log; git-ignored), `.claude/` (commands, skills, agents, rules, hooks, settings).

Zones are defined by TACM. Nodes inside `knowledge/` are defined by the space.

Every zone folder and every node folder has an `index.md`: one line per entry,
`* [name](path) - one sentence`. Only the root `index.md` has frontmatter.

Viewing: `space.html` (live map), or any markdown editor. Obsidian is optional (preset in the
skill's `assets/obsidian/`). Frontmatter may be inline or block style; `tacm.py` reads both.

## 3. Session continuity

- `/start` reads the maps, the brief, notes and plan; runs `tacm.py status`, `check`,
  `drafts`, a context pack for the first proposal and `view`; shows the three spheres, what
  changed, proposals with their context size, tools; asks what we do.
- `/close` catches unsaved items, shows the ripple of open changes, writes
  `sessions/YYYY-MM-DD.md` (Done / Changed / Decisions / Next), asks "what's for tomorrow?"
  (updates `work/plan.md`), asks about a durable note (`NOTES.md`), prints the receipt, then a
  background agent rebuilds `sessions/_brief.md` from the last 7 notes: max 100 lines, by topic.
- Writing is complete (session notes are never rewritten); reading is short and current
  (the brief). The brief is working context, not knowledge: what matters goes to
  `knowledge/` during work, not at the end.
- A SessionStart hook greets the user with one line (`type /start`); the status line keeps
  the three spheres visible during the whole session.

## 4. Knowledge: nodes, map, files, relations

**Node** = a folder in `knowledge/` with one purpose (concepts, processes, markets,
decisions, findings…). Nodes are designed per space by the configurator.

**Map** = the table in `knowledge/index.md`, the single source of node relations:

| Node | Purpose | Reads from | Load when | Save |
|---|---|---|---|---|
| domain | glossary, regulations, stakeholders | sources | always for analysis | early |
| processes | how work flows | domain | process change | matured |

- `Reads from` is written in one direction; "affects" is computed (`tacm.py affects`).
- `Load when` tells the orchestrator when to open a node; context packs also use it.
- `Save` tells when a node takes knowledge: `early` (scaffolding that helps build the
  rest, saved as draft as soon as it is useful) or `matured` (target knowledge, saved
  after grilling).
- The mermaid diagram is generated: `tacm.py map --write`.
- Replication: `knowledge/shared/<node>/` + `knowledge/<object>/<node>/` (same nodes for
  every application, client, department or market). The map lists bare node names.
- A `matured` node may hold `status: draft` files: a claim not yet confirmed.

**Node index** points to the map and lists files; it never repeats relations.

**File frontmatter**: `type` (required), `title`, `description`, `status`
(`draft | stable | review | refuted`), `generated`, `accepted`, relations. `review` marks a
flagged file whose fix was postponed; it returns to `stable` after the review.

**Relations** (universal across domains):

| Relation | Meaning | Flags for review on change? |
|---|---|---|
| `based_on` | follows from, is justified by | yes |
| `implements` | makes something general concrete | yes |
| `verifies` | checks or confirms | yes |
| `supersedes` | replaces an older version (pairs with `archive/`) | no |
| `relates_to` | informative reference | no |

Science: hypothesis `based_on` literature, result `verifies` hypothesis.
Law: interpretation `based_on` article, amendment `supersedes` old act.
IT: story `based_on` process, design `implements` story, test `verifies` story.
Learning: exercise `based_on` concept, a checked answer `verifies` the understanding.

Hashes on review relations are written by `tacm.py stamp` at the save point; the hash covers
the target's body and its `status`, so other metadata edits do not alarm dependents, but new
content or a refutation does. A flag clears when the dependent is reviewed and stamped again.
A link to a folder follows a stream: any new or changed file there changes the hash, and the
check counts files accepted after the dependent.

`work/`: one folder per analysis, `_analysis.md` (`about`, `goal`, `status: active |
parked | done | failed`), rounds as `v1.md`, `v2.md`. No relations, no hashes.

## 5. Building blocks and profiles

How knowledge lives depends on the space. Four blocks (ids used in `profile:`):

| Block | Shape | What a change triggers |
|---|---|---|
| `chain` | A → B → C (requirement → design → code → test) | review of direct children only; next level when a child changes |
| `replication` | same nodes per object + shared nodes | a shared change flags dependents in every object |
| `stream` | observations accumulate, a synthesis is made from time to time | the synthesis shows "N newer files" |
| `verification` | a claim is tested by experiment or test | `refuted` flags everything that stood on it |

A profile is a combination of blocks. The catalogue (`profiles.md`) is open: a new
combination is saved as a new profile. Impact analysis knows only the blocks.

## 6. Impact: check and ripple

- `tacm.py check` (zero tokens) scans every file in `knowledge/`, `artifacts/` and `builds/`
  that declares relations and reports: upstream changed, upstream refuted, upstream has a
  newer version (`supersedes`, also for sources), broken links, links into `archive/`, links
  the map does not allow, links without a hash. `check builds/<name>` limits it to one build.
- `tacm.py ripple [path]` draws the tree of what is affected: 🔴 files to review now (their
  direct upstream changed), ⚪ files further down that follow only if their parent changes
  after its review. No argument: every current change.
- Three moments: after a save; at `/start`; at `/close`. Review = read the change and the
  dependent, propose an edit or "no change", approve, set `status: stable`, stamp.
- `chain` behaviour comes for free: only direct links are flagged, so there is no avalanche;
  the ripple shows how far it could go.

## 7. Context packs

`tacm.py context "<task>"` computes what a task needs, without reading the space:
1. Scores knowledge (and build) files against the task words: path and title first, then
   description, then body; the node's purpose and `Load when` add weight.
2. Takes the best matches and adds what they stand on (two levels of review relations; for
   a followed stream, its newest files).
3. Fits the list into a token budget (default 8000, at most 10 files) and marks files that
   need review, drafts and refuted claims.

The orchestrator reads the pack first and more only if the task proves it needs more. The
same pack is what a subagent, another model or a build session receives. `--paths` prints
paths only. Words of the task in any language work; matching is by word stems.

## 8. Builds

A build turns knowledge into something made. Each has `builds/<name>/BUILD.md`:
`type: Build`, `location` (`here` or a path to another repository), `based_on` the knowledge
it follows (stamped), and a body: parts, which knowledge each part follows, how to run it.

- **Here**: the files live in `builds/<name>/`. Markdown inside (specs, BOM, notes) may carry
  its own `based_on`; code is represented by the manifest.
- **Another repository**: the manifest stays in this space, so check still flags the build;
  the other repository's `CLAUDE.md` gets a short block that points back to this space (where
  knowledge lives, how to run `check builds/<name>` and `context`).
- What a build teaches (a measurement, a failed approach) comes back through a save point.
- `/tacm build` (skill `building-from-knowledge`) creates and links builds.

## 9. Seeing the space: status, status line, live map, receipt

All four are produced by `tacm.py`, from files, at zero tokens:
- `status`: the three spheres in a few lines (used by `/start`).
- `statusline`: one line in Claude Code's status bar (terminal), refreshed as files change:
  space · EXPLORE sources ▸tasks · KNOW files ⚠to review ✎drafts · BUILD items 🔗affected.
- `view`: `space.html`, a single self-contained page: Explore | Know (one column per layer
  of the map) | Build, every file coloured by state, edges for relations; hover shows what a
  file stands on and what stands on it; ⚡ Ripple highlights every open change. Opens in a
  browser or in the Claude desktop app's browser pane. Regenerated at `/start`, save points
  and `/close`.
- `receipt`: what the session read and wrote (from the activity hook), how much of the
  space it had to read, the graph state.

## 10. The orchestrator: how work flows

1. **Just talk.** The user asks, pastes links and videos, asks for research. Material goes to
   `sources/` with origin and date; questions are answered from knowledge, with paths and status.
2. **Follows one thread.** The task comes from the plan or the user. A new topic → "add it to the plan?".
3. **Grills first.** Overview → first principles → deep dive, as rounds in `work/<topic>/`.
   Asks "save now, or keep grilling?". With `diagrams: always`, every round ends with a diagram.
4. **Saves early where it helps.** Nodes marked `early` get drafts as soon as they help.
5. **Makes save points.** One list sorted by the zone test → one question
   `[Yes] [Change] [Not now]` → write, update indexes, stamp, check, ripple, view.
6. **Knows instead of reading.** Maps first, a context pack for the task, then only what it proves it needs.
7. **Proposes tools.** When a task would go better with a tool the space does not have, says
   which and how to add it; asks before using any tool it has.
8. **Suggests, never decides,** promotion to knowledge, rendering of artifacts and starting a build.

Example day: `/start` shows the spheres and "1 change: battery decision → 2 files" → review
→ user pastes a video → captured to `sources/video/` → round v2 in `work/esc-thermal/` with a
diagram → save point (one list, one yes) → ripple shows the build affected → "update the BOM
in builds/power-board?" → `/close` prints the receipt.

## 11. Capabilities

- `capabilities/index.md` is the registry: one line per skill, agent, tool, connector or
  flow, with "When:". `/start` reads only the registry.
- Skills and agents live in `.claude/skills/` and `.claude/agents/` (Claude Code discovers
  them only there); the registry points to them. Built in: `shaping-tacm-spaces`,
  `capturing-sources`, `building-from-knowledge`, agent `brief-writer`.
- `capabilities/tools/` holds scripts; `capabilities/connectors/` holds descriptions of
  MCP servers and APIs (configuration in `.mcp.json`); `capabilities/flows/` holds flows.
- What to propose and how to add it: `capabilities.md` in this skill.

## 12. Archive

One root `archive/` with mirrored paths. The agent fixes links to a moved file and notes
the move in the session note. `archive/` is skipped by search (`.ignore`) and by rule.
There is no "valid until" field: outdated means archived.

## 13. Principles

1. Structure is the interface; plain text everywhere.
2. One source for every fact: the map for node relations, frontmatter for file relations.
3. Load only what the task needs: maps, then a context pack.
4. Grill first, save when it is worth keeping, but let scaffolding nodes take drafts early.
5. Ask before writing and before using any capability.
6. Detect with scripts, judge with the model, decide with the human.
7. Knowledge stays true all the way down: what changes flags what stands on it, builds included.
8. The space adapts: structure can change at any time through the TACM skill.
