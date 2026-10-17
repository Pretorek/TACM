<p align="center">
  <img src="assets/hero.jpg" alt="TACM — Your AI forgets. Your space doesn't." width="100%">
</p>

<p align="center">
  <a href="https://claude.com/claude-code"><img src="https://img.shields.io/badge/built%20for-Claude%20Code-D97757?style=flat-square" alt="Built for Claude Code"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-2DD4BF?style=flat-square" alt="Apache 2.0"></a>
  <img src="https://img.shields.io/badge/python-3.9%2B-8B5CF6?style=flat-square" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/dependencies-zero-F59E0B?style=flat-square" alt="Zero dependencies">
  <img src="https://img.shields.io/badge/version-1.0-E6EDF3?style=flat-square" alt="v1.0">
</p>

<p align="center">
  <a href="#-quick-start">Quick start</a> ·
  <a href="#-see-it-in-action">Demo</a> ·
  <a href="#-a-real-space-end-to-end">Example</a> ·
  <a href="#-faq">FAQ</a> ·
  <a href="#-specification">Docs</a>
</p>

---

<p align="center">
  <img src="assets/how-it-works.jpg" alt="The original project knowledge flow that creates a full symbiosis between humans and AI. With TACM, every project, from research and scientific work and personal projects to application implementation, becomes a knowledge-building machine and a continuous growth engine. Material flows from sources/ into work/, where analyses run in rounds; at a save point you say yes and it becomes connected knowledge/, which feeds artifacts/ and gives context for the next round." width="100%">
</p>

<h3 align="center">Total Adaptive Context Methodology. Unstoppable.</h3>

---

## 🧩 The problem

<p align="center">
  <img src="assets/before-after.jpg" alt="Without TACM: every session starts from zero, notes don't connect, changes go stale silently. With TACM: it remembers, connects and flags exactly what changed." width="100%">
</p>

Working with an AI agent on anything serious hits the same four walls:

- 🔁 **Every session starts from zero.** Yesterday's decisions live in a chat you will never reopen.
- 🧱 **Knowledge piles up, but does not connect.** Nobody knows what depends on what.
- 🕳️ **Changes go unnoticed.** A regulation, a requirement or a hypothesis changes, and everything built on it quietly goes stale.
- 🎯 **The agent reads too much or too little.** Dump everything in and it gets lost; give it too little and it guesses.

TACM turns a plain folder into a **living space**: a structure the agent can run, a knowledge graph a script can check, and a rhythm in which **you decide and the agent proposes**.

## 🎬 See it in action

<p align="center">
  <img src="assets/impact-demo.gif" alt="One metric definition changes and TACM flags the nine files across two departments that were built on it" width="100%">
</p>

<p align="center"><i>One metric definition changes. A script finds the <b>nine files in two departments</b> that were built on it.<br>
Zero tokens spent on detection. The agent proposes fixes; you approve.</i></p>

## ⚙️ How it works

| | |
|---|---|
| **1 · Set up in three questions** | `/tacm setup` asks what you will do, for how long, and who you are. You get a complete proposal (profile, knowledge nodes, map, tools, first plan) and accept it with one click. |
| **2 · Work in rounds** | The agent grills each topic in `work/`: overview → first principles → deep dive. No rushing to conclusions. |
| **3 · Save with one *yes*** | At every save point the agent lists what goes where. You say yes; it writes, stamps the links and checks what the change affects. |
| **4 · Pick up tomorrow** | `/close` writes a session note and a short brief. `/start` opens tomorrow exactly where you left off. |

## 🌍 What you can build with it

<table>
  <tr>
    <td width="33%" valign="top"><b>🔬 Research</b><br>Literature → hypotheses → experiments → findings. A refuted hypothesis flags everything that stood on it.</td>
    <td width="33%" valign="top"><b>🏗️ Applications</b><br>Processes → requirements → design → tests. A changed process flags the stories and the design built on it.</td>
    <td width="33%" valign="top"><b>📈 Market watch</b><br>Observations stream in; the synthesis tells you when it's time to refresh.</td>
  </tr>
  <tr>
    <td valign="top"><b>⚖️ Regulation &amp; compliance</b><br>A law or a standard changes; every interpretation and procedure based on it lights up.</td>
    <td valign="top"><b>🏭 Operations &amp; quality</b><br>KPIs, pilots, standard work and an ISO evidence trail across many departments.</td>
    <td valign="top"><b>📚 Living handbooks</b><br>Conventions and best practices that keep improving and stay verified.</td>
  </tr>
</table>

Four building blocks (**chain**, **replication**, **stream**, **verification**) combine into a profile that fits *your* kind of work. A new combination becomes a new profile.

## ✨ Why TACM

| | |
|---|---|
| 🧠 **Remembers across sessions** | Session notes and a rebuilt brief. No more re-explaining yesterday. |
| 🕸️ **Knowledge is a graph** | Typed relations (`based_on`, `implements`, `verifies`) with a hash of what each file saw. |
| ⚡ **Catches change, for free** | Impact detection is a script, not an LLM: zero tokens, exact results. |
| 🔥 **Grills before it saves** | Topics mature in rounds before they become knowledge. |
| 🧭 **Knows instead of reading** | Maps first, then only what the task needs. `/start` reads small maps, not your whole space. |
| ✋ **You stay in charge** | Nothing becomes knowledge without your *yes*, enforced by Claude Code permissions, not by a polite prompt. |
| 🔧 **Reshapes itself** | `/tacm change` adds nodes or blocks and keeps the maps, links and your guide consistent. |
| 🤖 **Grows into automation** | Repeatable work becomes a flow with gates, from every-step review to fully automatic, and it never writes knowledge on its own. |

## 🚀 Quick start

Requirements: [Claude Code](https://claude.com/claude-code) and Python 3.9+ (standard library only).

```bash
git clone https://github.com/Pretorek/TACM.git tacm
cp -R tacm/template ~/spaces/my-space
cd ~/spaces/my-space
claude
```

Then, in Claude Code:

```
/tacm setup
```

Three questions, one preview, one click. The configurator builds the space and writes `GUIDE.md`, a guide to *your* space in *your* language. From then on, every day is the same:

```
/start   →   work   →   💾 save point   →   /close
```

## 🏭 A real space, end to end

[`examples/halden-ci/`](examples/halden-ci/) is a fully configured space of an Operational Excellence team in a (fictional) manufacturer: three departments, six months of synthetic KPI data, pilots, standards and an ISO 9001 evidence trail. Replay three acts and watch the space react:

| Act | What happens | What TACM flags |
|---|---|---|
| **1 · The month closes** | October KPIs arrive | 4 diagnoses written before the new data |
| **2 · The pilot says no** | A pilot refutes a root cause | The opportunity built on it |
| **3 · The definition changes** | OTIF is now measured at receipt | **9 files across 2 departments** |

```bash
examples/halden-ci/scenarios/play.sh 3
```

Read the full story in [WALKTHROUGH.md](examples/halden-ci/WALKTHROUGH.md).

## ❓ FAQ

<details>
<summary><b>Is this RAG or a vector database?</b></summary>

No. A space is plain markdown with frontmatter. The agent navigates small maps (`index.md` files, the knowledge map, the capability registry) and loads only what the task needs. No embeddings and no infrastructure.
</details>

<details>
<summary><b>How many tokens does it cost?</b></summary>

`/start` reads a handful of small maps and a brief of at most 100 lines, not your space. Impact detection (`tacm.py check`) is a Python script and costs zero tokens.
</details>

<details>
<summary><b>Will the agent write things on its own?</b></summary>

Not into `knowledge/`. Writes there go through Claude Code's own `ask` permission rules, so you see a prompt every time. Skills, connectors and external writes (Jira, Notion, mail) are always asked separately.
</details>

<details>
<summary><b>Am I locked in?</b></summary>

No. It's markdown, frontmatter and one standard-library Python script. Version 1.0 is built for Claude Code; a model-agnostic edition (`AGENTS.md` core with adapters) is on the roadmap.
</details>

<details>
<summary><b>Do I need Obsidian?</b></summary>

No, any editor works. [Obsidian](https://obsidian.md) is a nice optional viewer: say "yes" in the `/tacm setup` preview and the space gets settings that keep TACM's conventions (markdown links, `archive/` hidden from search, pasted images in `sources/attachments/`). Keep each space its own vault, because inside another vault Claude Code would also load that vault's `CLAUDE.md`. `.claude/` stays hidden in Obsidian, as all dot-folders do.
</details>

## 📖 Under the hood

<details>
<summary><b>Five zones and how knowledge flows</b></summary>

```mermaid
flowchart LR
    S[("sources/<br/>material as received")] --> W["work/<br/>analyses in rounds<br/>+ plan"]
    W -->|save point<br/>you say yes| K["knowledge/<br/>accepted, connected<br/>nodes"]
    K --> A["artifacts/<br/>documents, diagrams,<br/>reports, code"]
    K -.->|outdated| X[("archive/")]
    W -.->|drafts done| X
    K -->|context for the next round| W
```

Every space has the same five zones. What lives inside `knowledge/` (the **nodes**) is designed for your work: `markets` and `competitors` for competitive intelligence; `processes`, `requirements` and `design` for a product; `literature`, `hypotheses` and `findings` for research.
</details>

<details>
<summary><b>The knowledge graph and impact analysis</b></summary>

A single table in `knowledge/index.md` says which node reads from which, when to load it, and when it takes knowledge. Files say what they stand on (`based_on`, `implements`, `verifies`), with a hash of what they saw.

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

*A regulation in `domain` changes → `tacm.py check` flags the processes and requirements built on it.*
</details>

<details>
<summary><b>A day in a space</b></summary>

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
</details>

<details>
<summary><b>What is in a space</b></summary>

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
</details>

<details>
<summary><b>Commands</b></summary>

| Command | What it does |
|---|---|
| `/start` | Opens a session: state, files to review, drafts, proposals from the plan. |
| `/close` | Closes a session: leftovers, session note, plan for tomorrow, brief. |
| `/tacm setup` | First configuration of a space. |
| `/tacm change` | Reshapes nodes, map, profile or capabilities. |
| `/tacm flow` | Designs a repeatable multi-stage flow. |
| `/flow run <name>` · `/flow status` | Runs a flow · shows its last run. |

Tool: `python3 capabilities/tools/tacm.py check | stamp | affects | map | drafts`.
</details>

## 📐 Specification

The methodology lives where the agent reads it, inside the TACM skill of every space:

- [Methodology](template/.claude/skills/shaping-tacm-spaces/references/methodology.md): zones, nodes, map, relations, blocks, impact analysis, the orchestrator.
- [Profiles](template/.claude/skills/shaping-tacm-spaces/references/profiles.md): eight starter maps and how to compose your own.
- [Flows](template/.claude/skills/shaping-tacm-spaces/references/flows.md): stages, gates, HITL levels, triggers.
- [Orchestrator](template/CLAUDE.md): the rules the agent follows in every session.

## 🗺️ Roadmap

- ✅ **1.0**: Claude Code spaces with zones, a knowledge graph with impact analysis, profiles, sessions, save points, a configurator and flows.
- 🔜 **Next**: a model-agnostic edition (`AGENTS.md` core with adapters for other agents), richer document ingestion (manuals and specifications broken into chapters readable by both model and human), and advanced multi-stage workflows.
- 🏢 **For organisations**: guided implementations of TACM in teams and companies.

## 📄 License

[Apache License 2.0](LICENSE): free to use, change and build on, also commercially. Keep the [NOTICE](NOTICE) file in copies and forks. The license does not grant use of the names "TACM" or "Ingenious".

Created by **Ingenious Damian Włodarczyk**. Guided implementations of TACM in teams and companies: Ingenious.

## 🙏 Credits

TACM builds on two open ideas and goes its own way from both:
[Interpretable Context Methodology](https://github.com/RinDig/Interpretable-Context-Methodology) (folder structure as orchestration, staged context) and
[Open Knowledge Format](https://github.com/GoogleCloudPlatform/open-knowledge-format) (knowledge as markdown with frontmatter, progressive disclosure, provenance).

---

<p align="center">
  <b>If TACM saves you from starting from zero, give it a ⭐.</b> It helps others find it.
</p>
