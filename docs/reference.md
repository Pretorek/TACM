# Reference

Contents
1. Commands in Claude Code
2. tacm.py
3. Layout of a space
4. Frontmatter
5. index.md keys
6. Hooks and settings

---

## 1. Commands in Claude Code

| Command | What it does |
|---|---|
| `/start` | Opens a session: three spheres, what changed, next steps with context sizes, tools. |
| `/close` | Saves leftovers, shows open ripples, writes the session note, plan, receipt, rebuilds the brief. |
| `/tacm setup` | First configuration: three questions, tools, one preview, `GUIDE.md`. |
| `/tacm change` | Reshapes nodes, map, profile, tools. |
| `/tacm flow` | Designs a repeatable multi-stage flow. |
| `/tacm build` | Starts a build on knowledge, here or in another repository. |
| `/flow run <name>` · `/flow status` | Runs a flow · shows its last run. |

## 2. tacm.py

`python3 capabilities/tools/tacm.py <command>`. Standard library, zero tokens.

| Command | Output |
|---|---|
| `status [--json]` | The three spheres. |
| `statusline` | One line for the status bar (reads stdin; cached in `.tacm/`). |
| `view [--open] [--out FILE]` | Writes `space.html`, the live map. `?ripple` in the URL opens Ripple mode. |
| `check [scope] [--json]` | Links to review: changed, refuted, superseded; broken, archived, outside the map, unstamped. Exit 1 if anything to review. |
| `ripple [path] [--depth N]` | Tree of what a change affects (no path: every open change). |
| `affects <path or node>` | Who depends on a file, folder or node. |
| `drafts` | Knowledge files with `status: draft`. |
| `context "<task>" [--budget N] [--max N] [--paths]` | The files a task needs. |
| `stamp <file>...` | Records current hashes on a file's review links. |
| `map [--write]` | Mermaid diagram of the knowledge map. |
| `receipt` | What the last session read and wrote. |
| `doctor` | Verifies the structure. |
| `version` | Tool and space format versions. |

## 3. Layout of a space

```
my-space/
├── CLAUDE.md          orchestrator (your space block between markers)
├── GUIDE.md           your guide, in your language
├── index.md           space map; tacm_version, profile, language, diagrams
├── NOTES.md           durable notes
├── space.html         live map (generated)
├── sources/           EXPLORE  material as received, sources/<kind>/<date>-<slug>.md
├── work/              EXPLORE  analyses in rounds; plan.md
├── knowledge/         KNOW     nodes + index.md (the map)
├── artifacts/         BUILD    finished outputs
├── builds/            BUILD    <name>/BUILD.md + files (or a pointer to another repo)
├── archive/           outdated files, path mirrored
├── sessions/          session notes, _brief.md
├── capabilities/      registry, tools/, connectors/, flows/
├── .tacm/             local state: status cache, activity log (git-ignored)
└── .claude/           commands, rules, skills, agents, hooks, settings
```

## 4. Frontmatter

Knowledge, artifacts and build files (only `type` is required):

| Key | Meaning |
|---|---|
| `type` | Any type the space names (Concept, Requirement, Decision, Build…). |
| `title`, `description` | Shown in maps, packs and the live map. |
| `status` | `draft` · `stable` · `review` (flagged, fix postponed) · `refuted`. |
| `generated`, `accepted` | `{ by, at }`: who wrote it, who accepted it, when. |
| `based_on`, `implements`, `verifies` | Review relations: `{ path, hash }`; hashes written by `stamp`. |
| `supersedes`, `relates_to` | Informative relations: paths. |
| `location` | Builds only: `here` or a path to another repository. |

Sources: `type: Source`, `kind`, `title`, `origin`, `captured`, `by`, optional `supersedes`.
Analyses (`work/<topic>/_analysis.md`): `about`, `goal`, `status` (`active` · `parked` · `done` · `failed`).

## 5. index.md keys

```yaml
tacm_version: "1.1"
profile: [chain, stream, verification]   # building blocks
language: en                             # the agent speaks it; status line labels follow (en, pl, de)
diagrams: always                         # always | on-request
```

## 6. Hooks and settings

`.claude/settings.json` of a space:

| Piece | What it does |
|---|---|
| `permissions.ask: Edit(/knowledge/**)` | Every edit in `knowledge/` asks you first. |
| `statusLine` | `tacm.py statusline`. |
| `SessionStart` → `session_start.py` | One-line greeting (`type /start`), shown to you, not to the model. |
| `PreToolUse` → `guard_knowledge.py` | Denies writes to `knowledge/` while a flow runs in `auto` mode. |
| `PostToolUse` → `activity.py` | Logs paths and sizes of files read and written to `.tacm/activity/` (for the receipt). |

`install.py upgrade` merges this file: your own settings and hooks stay.
