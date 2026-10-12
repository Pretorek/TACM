# TACM methodology (v1.0)

Contents
1. Idea
2. Zones and system files
3. Session continuity
4. Knowledge: nodes, map, files, relations
5. Building blocks and profiles
6. Impact analysis
7. The orchestrator: how work flows
8. Capabilities
9. Archive
10. Principles

---

## 1. Idea

A TACM space is a folder in which a person and an AI agent work together on one area:
a product, a portfolio of systems, a market, a field of research, a body of regulation.
The agent does not only retrieve knowledge; it works with it, grows it and keeps it
consistent. The final result is whatever the problem needs: documentation, code, a
recurring analysis, a convention that keeps improving, a whole application.

Three ideas carry everything:
- **Structure is the interface.** Plain markdown files in known places. Any human can
  open, read and edit them; the agent reads exactly what the task needs.
- **Knowledge is a graph, not a pile.** Nodes say what they read from; files say what they
  stand on. When something changes, a script knows what to review.
- **The human decides, the agent proposes.** Nothing is written without a question, and
  nothing becomes knowledge without acceptance.

## 2. Zones and system files

Five zones, the same in every space:

| Zone | Role | Test |
|---|---|---|
| `sources/` | material we work on, as received | someone else's material? |
| `work/` | analyses in progress, the plan | still changing? |
| `knowledge/` | accepted knowledge in nodes | settled truth that stays? |
| `artifacts/` | finished outputs | to hand over or show? |
| `archive/` | outdated files, path mirrored | no longer valid? |

System files: `CLAUDE.md` (orchestrator), `index.md` (space map, `tacm_version`,
`profile`), `GUIDE.md` (for the user, in their language), `NOTES.md` (durable notes),
`sessions/` (session notes + `_brief.md`), `capabilities/` (registry, tools, connectors,
flows), `.claude/` (commands, skills, agents, rules, hooks, settings).

Zones are defined by TACM. Nodes inside `knowledge/` are defined by the space.

Every zone folder and every node folder has an `index.md`: one line per entry, `* [name](path) - one sentence`.
Only the root `index.md` has frontmatter.

Viewing: any markdown editor works. Obsidian is an optional, recommended viewer (preset
in the skill's `assets/obsidian/`): markdown links, `archive/` hidden, mermaid rendered.
Frontmatter may be written inline or in block style; `tacm.py` reads both.

## 3. Session continuity

- `/start` reads the maps, the brief, notes and plan; runs `tacm.py check` and `drafts`;
  shows state and proposals; asks what we do.
- `/close` catches unsaved items, writes `sessions/YYYY-MM-DD.md` (Done / Changed /
  Decisions / Next), asks "what's for tomorrow?" (updates `work/plan.md`), asks about a
  durable note (`NOTES.md`), then a background agent rebuilds `sessions/_brief.md` from the
  last 7 notes: max 100 lines, grouped by topic.
- Writing is complete (session notes are never rewritten); reading is short and current
  (the brief). The brief is working context, not knowledge: what matters goes to
  `knowledge/` during work, not at the end.

## 4. Knowledge: nodes, map, files, relations

**Node** = a folder in `knowledge/` with one purpose (domain, processes, markets,
decisions, findings…). Nodes are designed per space by the configurator.

**Map** = the table in `knowledge/index.md`, the single source of node relations:

| Node | Purpose | Reads from | Load when | Save |
|---|---|---|---|---|
| domain | glossary, regulations, stakeholders | sources | always for analysis | early |
| processes | how work flows | domain | process change | matured |

- `Reads from` is written in one direction; "affects" is computed (`tacm.py affects`).
- `Load when` tells the orchestrator when to open a node. It never opens nodes otherwise.
- `Save` tells when a node takes knowledge: `early` (scaffolding that helps build the
  rest, saved as draft as soon as it is useful) or `matured` (target knowledge, saved
  after grilling). Examples: `markets` early, `competitors` matured; for an accountant
  `report-schedule` early, `ledger-data-model` matured.
- The mermaid diagram is generated: `tacm.py map --write`.
- Replication: `knowledge/shared/<node>/` + `knowledge/<object>/<node>/` (same nodes for
  every application, client or market). The map lists bare node names; the folders carry the objects.
- A `matured` node may hold `status: draft` files: a claim or proposal written down after
  grilling but not yet confirmed (a root cause awaiting its pilot, a metric awaiting agreement).

**Node index** points to the map and lists files; it never repeats relations.

**File frontmatter**: `type` (required), `title`, `description`, `status`
(`draft | stable | review | refuted`), `generated`, `accepted`, relations. `review` marks a
flagged file whose fix was postponed ("Not now"); it returns to `stable` after the review.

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

Hashes on review relations are written by `tacm.py stamp` at the save point; the hash
covers the target's body and its `status`, so other metadata edits do not alarm
dependents, but new content or a refutation does. A flag clears when the dependent is
reviewed and stamped again. A link to a folder follows a stream: any new or changed file
there changes the hash, and the check counts files accepted after the dependent.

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

## 6. Impact analysis

- Detection is a script (`tacm.py check`), zero tokens: changed upstream, refuted upstream,
  upstream with a newer version (`supersedes`, also for new versions of sources), broken links, links into `archive/`, links the map does not allow, links without a hash.
- Three moments: after a save to `knowledge/`; at `/start` ("⚠️ N files to review");
  during review (read the change and the dependent, propose an edit or "no change",
  approve, set `status: stable`, stamp).
- `chain` behaviour comes for free: only direct links are checked, so there is no avalanche.

## 7. The orchestrator: how work flows

TACM is above all work with an AI that holds a rich context. The orchestrator:

1. **Follows one thread.** The task comes from the plan or the user. A new topic mid-work
   → "add it to the plan?".
2. **Grills first.** Overview → first principles → deep dive, as rounds in `work/<topic>/`.
   Asks "save now, or keep grilling?". Does not rush knowledge.
3. **Saves early where it helps.** Nodes marked `early` get drafts as soon as they help
   build the rest (a market segment, a decision). Drafts still pass a save point.
4. **Makes save points.** Decided / produced / topic changes → one list sorted by the zone
   test → one question `[Yes] [Change] [Not now]` → write, update indexes, stamp, check.
5. **Asks before every tool.** Skills, agents, tools, connectors: always ask. Writing
   outside the space is a separate question. Exception: TACM's own housekeeping inside
   `/start`, `/close` and save points (`tacm.py check | drafts | stamp`, the `brief-writer`
   agent) runs as part of those steps, which the user already started or approved.
6. **Suggests, never decides,** promotion to `knowledge/` and rendering of artifacts
   ("this process analysis looks ready: draw.io diagram and save to processes, or keep
   grilling?").
7. **Knows instead of reading.** Maps first, then only what `Load when` and the task need.

Example day: `/start` proposes task A → user remembers Jira epics → "add to Now?" →
registry has a Jira connector → "use it to fetch epics?" → work → save point (one list,
one yes) → "send descriptions to Jira?" (separate) → "next from the plan: task A?".

## 8. Capabilities

- `capabilities/index.md` is the registry: one line per skill, agent, tool, connector or
  flow, with "When:". `/start` reads only the registry.
- Skills and agents live in `.claude/skills/` and `.claude/agents/` (Claude Code
  discovers them only there); the registry points to them.
- `capabilities/tools/` holds scripts; `capabilities/connectors/` holds descriptions of
  MCP servers and APIs (configuration in `.mcp.json`); `capabilities/flows/` holds flows.
- Optional monitoring of the outside world (weekly checks of a law, a market) is a flow
  with a schedule, switched on only where needed.

## 9. Archive

One root `archive/` with mirrored paths. The agent fixes links to a moved file and notes
the move in the session note. `archive/` is skipped by search (`.ignore`) and by rule.
There is no "valid until" field: outdated means archived.

## 10. Principles

1. Structure is the interface; plain text everywhere.
2. One source for every fact: the map for node relations, frontmatter for file relations.
3. Load only what the task needs.
4. Grill first, save when it is worth keeping, but let scaffolding nodes take drafts early.
5. Ask before writing and before using any capability.
6. Detect with scripts, judge with the model, decide with the human.
7. The space adapts: structure can change at any time through the TACM skill.
