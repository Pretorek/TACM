# Operational Excellence — your guide

This space is where the CI team studies Halden's departments, measures them, finds where
improvement adds the most value, proves it with pilots and turns what works into
standard work. It lives for years and grows department by department.

## How a day looks

1. Open Claude Code here and type `/start`. You get the state, files to review, drafts and proposals.
2. Pick a task or say what you want. Example: "Let's judge EXP-03 with the October data."
3. Work in conversation. The agent analyses in rounds (overview → first principles → deep dive) and keeps them in `work/`.
4. When something is decided or ready, the agent shows one save list. Answer Yes / Change / Not now.
5. End with `/close`. It writes the session note and asks what's for tomorrow.

## What lives where

| Folder | What you will find |
|---|---|
| `sources/` | KPI exports (`data/<department>/<month>.csv`), QMS manual section 9, management review minutes, interviews, gemba sheets |
| `work/` | analyses in rounds; `work/plan.md` is your task list; monthly flow runs |
| `knowledge/shared/metrics/` | what we measure and exactly how: formula, unit, direction, owner, target |
| `knowledge/shared/methods/` | how we decide a KPI really changed (XmR), how pilots and A3 work, ISO 9001 mapping |
| `knowledge/<department>/process/` | SIPOC of the department |
| `knowledge/<department>/measurements/` | one file per month with KPI results and signals |
| `knowledge/<department>/observations/` | what we saw and heard: gemba walks, interviews, workshops |
| `knowledge/<department>/diagnosis/` | health of the department, root-cause claims, measurement gaps |
| `knowledge/opportunities/` | ranked improvement backlog |
| `knowledge/experiments/` | pilots: which claim, what design, what result |
| `knowledge/standards/` | standard work adopted after a confirmed pilot |
| `knowledge/decisions/` | management review and steering decisions |
| `artifacts/` | A3 reports, management review packs |
| `archive/` | outdated files, kept but out of the way |

Departments studied: `assembly` (Line 2), `warehouse`, `customer-service`. Each has the
same four nodes; add the next one with `/tacm change`.

## Your knowledge map

```mermaid
graph LR
  sources[(sources)] --> metrics & methods & process & measurements & observations & decisions
  methods --> metrics
  decisions --> metrics
  metrics --> measurements --> diagnosis
  observations --> diagnosis
  process --> diagnosis
  metrics --> diagnosis
  diagnosis --> opportunities --> experiments --> standards
  decisions --> opportunities
  diagnosis --> experiments
  metrics --> experiments
```

What the arrows mean in practice:
- **A metric definition changes** → every month's measurements built on it are flagged:
  the numbers are no longer comparable until re-baselined.
- **A new month of measurements arrives** → the department's diagnosis is flagged as
  "N newer files": it was written before the new data.
- **A pilot refutes a root-cause claim** → the opportunity built on it is flagged; the
  claim stays in knowledge as `refuted`, because knowing what is *not* the cause is progress.
- **A standard implements an experiment**, so an auditor can walk from STD-04 back to
  the pilot, the claim and the gemba walk it came from.

## What the agent may use

- `kpi_calc.py` — monthly KPI table with XmR limits and signals; also lists metrics that are defined but not measured.
- `tacm.py` — impact check, stamps, map diagram, drafts.
- `monthly-kpi-review` flow — exports → measurements → signals (you review) → save proposals.
- `writing-a3-reports` skill — one-page A3 from knowledge, no invented numbers.
- `ms365` connector — reads the SharePoint export folder; drafts Teams posts only after you say yes.

The agent always asks before using any of them.

## Commands

| Command | What it does |
|---|---|
| `/start` | opens a session |
| `/close` | closes a session |
| `/flow run monthly-kpi-review` | runs the monthly review |
| `/tacm change` | reshapes this space (new department, new node, new connector) |
| `/tacm flow` | designs a repeatable procedure |

## Browsing in Obsidian

- Open this folder as a vault: Obsidian → Open folder as vault → this folder.
- Links are plain markdown, `archive/` is hidden from search and graph, pasted images go to `sources/attachments/`.
- `.claude/` is hidden in Obsidian (all dot-folders are). To see it, install a community
  plugin that reveals hidden folders (search "hidden" in Community plugins).
- Move or rename knowledge files through the agent. If you move one in Obsidian, the next
  `/start` reports the broken relation and the agent fixes it.
- Do not open this space inside another vault: Claude Code would also load that vault's CLAUDE.md.

## Good to know

- Nothing is saved without your yes.
- Ask "how does this work?" any time; the agent reads this guide.
- `process`, `measurements`, `observations`, `opportunities` and `decisions` take drafts early;
  `metrics`, `diagnosis`, `experiments` and `standards` wait until the topic was grilled.
- A ⚪ "not measured" in the monthly review is a finding, not an error: it is where to start measuring.
