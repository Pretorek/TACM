# TACM — Total Adaptive Context Methodology

**A framework for working in symbiosis with AI. Build whatever you need: an analysis, a
body of documentation, a research programme, a recurring report, a living convention,
a whole application.**

You bring judgement and goals. The AI brings a context that grows richer every session,
stays connected, and tells you what to revisit when something changes.

`v1.0` · for [Claude Code](https://claude.com/claude-code) · plain markdown, no database, no lock-in

![One metric definition changes and TACM flags the nine files across two departments that were built on it](assets/impact-demo.gif)

*One metric definition changes; a script finds the nine files in two departments built on it.
From the [continuous-improvement example](examples/halden-ci/) — replay it with `examples/halden-ci/scenarios/play.sh 3`.*

---

## Why

Working with an AI agent on anything serious hits the same walls:

- **Every session starts from zero.** Yesterday's decisions live in a chat you will not reopen.
- **Knowledge piles up, but does not connect.** Notes, exports and conclusions sit side by side; nobody knows what depends on what.
- **Changes go unnoticed.** A regulation, a requirement or a hypothesis changes, and everything built on it quietly goes stale.
- **The agent either reads too much or too little.** Dump everything into context and it gets lost; give it too little and it guesses.

TACM answers with a folder structure the agent can run, a knowledge graph a script can
check, and a working rhythm in which the human decides and the agent proposes.

## How it works

### One space, five zones

```mermaid
flowchart LR
    S[("sources/<br/>material as received")] --> W["work/<br/>analyses in rounds<br/>+ plan"]
    W -->|save point<br/>you say yes| K["knowledge/<br/>accepted, connected<br/>nodes"]
    K --> A["artifacts/<br/>documents, diagrams,<br/>reports, code"]
    K -.->|outdated| X[("archive/")]
    W -.->|drafts done| X
    K -->|context for the next round| W
```

Every space has the same five zones. What lives inside `knowledge/` — the **nodes** — is
designed for your work: `markets` and `competitors` for competitive intelligence,
`processes`, `requirements` and `design` for a product, `literature`, `hypotheses` and
`findings` for research.

### Knowledge is a graph

A single table in `knowledge/index.md` says which node reads from which, when to load it,
and when it takes knowledge. Files say what they stand on (`based_on`, `implements`,
`verifies`), with a hash of what they saw.

```mermaid
flowchart LR
    src[(sources)] --> domain
    domain --> processes
    processes --> requirements
    domain --> requirements
    requirements --> design
    requirements --> tests
    style domain fill:#fde68a,stroke:#b45309
    style processes fill:#fecaca,stroke:#b91c1c
    style requirements fill:#fecaca,stroke:#b91c1c
```

*A regulation in `domain` changes → `tacm.py check` flags the processes and requirements
that were built on it. Detection is a script (zero tokens); the agent proposes fixes;
you approve.*

### A day in a space

```mermaid
sequenceDiagram
    actor You
    participant O as Orchestrator (Claude Code)
    participant S as Space (files)
    You->>O: /start
    O->>S: read maps, brief, plan · run impact check
    O-->>You: state · ⚠️ 2 files to review · proposals
    You->>O: let's analyse the settlement process
    O->>S: rounds in work/settlement/ (overview → first principles → deep dive)
    O-->>You: 💾 save point: 3 files → knowledge, plan updated. Save?
    You->>O: yes
    O->>S: write · stamp links · check impact
    You->>O: /close
    O->>S: session note · plan for tomorrow · brief rebuilt in background
```

## What makes it different

| | TACM |
|---|---|
| **Adapts to the work** | Four building blocks — `chain`, `replication`, `stream`, `verification` — combine into profiles for products, portfolios, market watch, handbooks, research, testing, LLM pipelines. Your combination becomes a new profile. |
| **Grills before it saves** | The agent works a topic in rounds — overview, first principles, deep dive — before proposing knowledge. Scaffolding nodes (`markets`, `decisions`) take drafts early; target nodes wait until the work is mature. |
| **Knows instead of reading** | Maps first, then only what the task needs. `/start` reads seven small maps and notes, not your whole space. |
| **Catches change** | Typed relations with hashes. A changed, refuted or newly observed fact flags exactly what depends on it. |
| **Asks first** | One question per save point. Every skill, connector and tool is used only after you say yes (TACM's own checks run inside `/start`, `/close` and save points). Nothing becomes knowledge without your acceptance. |
| **Remembers across sessions** | `/close` writes a session note and rebuilds a short brief; `/start` picks up where you left off. |
| **Reshapes itself** | Missing a node or a block from another profile? `/tacm change` redesigns the space and keeps maps, links and your guide consistent. |
| **Grows into automation** | Repeatable work becomes a flow: stages, gates, a final handoff. From every-step review to fully automatic, and never writing knowledge on its own. |

## Quick start

Requirements: [Claude Code](https://claude.com/claude-code), Python 3.9+ (standard library only).

```bash
git clone https://github.com/Pretorek/tacm.git tacm
cp -R tacm/template ~/spaces/my-space
cd ~/spaces/my-space
claude
```

Then in Claude Code:

```
/tacm setup
```

Three questions — what you will do, one-off or long-term, your role and company — and
at most one more. You get a full proposal (profile, nodes, map, capabilities, first plan)
to accept or change. The configurator builds the space and writes `GUIDE.md`, a
guide to *your* space in your language. From then on: `/start`, work, `/close`.

## Browse it in Obsidian (optional)

A space is plain markdown, so any editor works. We recommend [Obsidian](https://obsidian.md)
(free, also for commercial use) for everyday browsing: folders, the rendered knowledge map,
PDFs and images side by side. Say "yes" to Obsidian in the `/tacm setup` preview and the
space gets settings that keep TACM's conventions: markdown links, `archive/` hidden from
search and graph, pasted images in `sources/attachments/`.

- `.claude/` stays hidden in Obsidian, as all dot-folders do; a community plugin that reveals hidden folders shows it.
- Keep each space its own vault. Inside another vault, Claude Code would also load that vault's `CLAUDE.md`.

## Example: a continuous-improvement department

[`examples/halden-ci/`](examples/halden-ci/) is a fully configured space of an Operational
Excellence team in a (fictional) manufacturer: three departments, six months of synthetic
KPI data, pilots, standards and an ISO 9001 evidence trail. Three replayable acts show the
space at work:

| Act | Event | What `tacm.py check` flags |
|---|---|---|
| 1 · the month closes | October KPIs arrive | 4 diagnoses written before the new data |
| 2 · the pilot says no | a pilot refutes a root cause | the opportunity built on it |
| 3 · the definition changes | OTIF is now measured at receipt | 9 files across 2 departments |

```bash
examples/halden-ci/scenarios/play.sh 3
```

Read the story in [WALKTHROUGH.md](examples/halden-ci/WALKTHROUGH.md).

## Commands

| Command | What it does |
|---|---|
| `/start` | Opens a session: state, files to review, drafts, proposals from the plan. |
| `/close` | Closes a session: leftovers, session note, plan for tomorrow, brief. |
| `/tacm setup` | First configuration of a space. |
| `/tacm change` | Reshapes nodes, map, profile or capabilities. |
| `/tacm flow` | Designs a repeatable multi-stage flow. |
| `/flow run <name>` · `/flow status` | Runs a flow · shows its last run. |

Tool: `python3 capabilities/tools/tacm.py check | stamp | affects | map | drafts`.

## What is in a space

```
my-space/
├── CLAUDE.md              orchestrator: how the agent works here
├── GUIDE.md               your guide (written by /tacm setup)
├── index.md               space map + profile
├── NOTES.md               durable notes
├── sources/               material as received
├── work/                  analyses in rounds · plan.md
├── knowledge/             nodes + index.md (the map)
├── artifacts/             finished outputs
├── archive/               outdated, path mirrored
├── sessions/              session notes · _brief.md
├── capabilities/          registry · tools/ · connectors/ · flows/
└── .claude/               commands · skills · agents · rules · hooks · settings
```

## Specification

The methodology lives where the agent reads it — inside the TACM skill of every space:

- [Methodology](template/.claude/skills/shaping-tacm-spaces/references/methodology.md) — zones, nodes, map, relations, blocks, impact analysis, the orchestrator.
- [Profiles](template/.claude/skills/shaping-tacm-spaces/references/profiles.md) — eight starter maps and how to compose your own.
- [Flows](template/.claude/skills/shaping-tacm-spaces/references/flows.md) — stages, gates, HITL levels, triggers.
- [Orchestrator](template/CLAUDE.md) — the rules the agent follows in every session.

## Roadmap

- **1.0** — Claude Code spaces: zones, knowledge graph with impact analysis, profiles, sessions, save points, configurator, flows.
- **Next** — a model-agnostic edition (`AGENTS.md` core with adapters for other agents); richer document ingestion (manuals and specifications broken down into chapters readable by both the model and the human); advanced multi-stage workflows.
- **For organisations** — guided implementations of TACM in teams and companies.

## License

[Apache License 2.0](LICENSE) — free to use, change and build on, also commercially.
Keep the [NOTICE](NOTICE) file in copies and forks. The license does not grant use of the
names "TACM" or "Ingenious".

Created by **Ingenious Damian Włodarczyk**. Guided implementations of TACM in teams and
companies: Ingenious.

## Credits

TACM builds on two open ideas and goes its own way from both:
[Interpretable Context Methodology](https://github.com/RinDig/Interpretable-Context-Methodology) (folder structure as orchestration, staged context) and
[Open Knowledge Format](https://github.com/GoogleCloudPlatform/open-knowledge-format) (knowledge as markdown with frontmatter, progressive disclosure, provenance).
