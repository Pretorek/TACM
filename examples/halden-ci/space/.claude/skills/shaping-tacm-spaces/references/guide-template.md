# GUIDE.md template

Write `GUIDE.md` in the user's language. Short, concrete, about THIS space, not about TACM
in general. Under 120 lines. Replace every `<…>`.

```markdown
# <Space name> — your guide

<Two sentences: what this space is for, in the user's own words from the interview.>

## How a day looks

1. Open Claude Code here and type `/start`. You get the state, files to review and proposals.
2. Pick a task or say what you want to do. Example: "<a realistic first task>".
3. Work in conversation. The agent analyses in rounds and keeps them in `work/`.
4. When something is decided or ready, the agent shows one save list. Answer Yes / Change / Not now.
5. End with `/close`. It writes the session note and asks what's for tomorrow.

## What lives where

| Folder | What you will find |
|---|---|
| `sources/` | <their material, e.g. "manuals, Jira exports, client documents"> |
| `work/` | analyses in progress; `work/plan.md` is your task list |
| `knowledge/<node>/` | <one row per node: purpose in their words> |
| `artifacts/` | <what they will hand over, e.g. "reports for the client"> |
| `archive/` | outdated files, kept but out of the way |

## Your knowledge map

<generated mermaid diagram>

<One sentence per arrow that matters: "When a regulation changes, the processes that
rely on it are flagged for review.">

## What the agent may use

<From the registry: each skill, agent, connector, flow with one line. The agent always
asks before using any of them.>

## Commands

| Command | What it does |
|---|---|
| `/start` | opens a session |
| `/close` | closes a session |
| `/tacm change` | reshapes this space (new node, new block, new connector) |
| `/tacm flow` | designs a repeatable procedure |
| `/flow run <name>` | runs a flow |

## Browsing in Obsidian (only if chosen at setup)

- Open this folder as a vault: Obsidian → Open folder as vault → <path>.
- Links are plain markdown, `archive/` is hidden from search and graph, pasted images go to `sources/attachments/`.
- `.claude/` is hidden in Obsidian (all dot-folders are). To see it, install a community
  plugin that reveals hidden folders (search "hidden" in Community plugins).
- Move or rename knowledge files through the agent. If you move one in Obsidian, the next
  `/start` reports the broken relation and the agent fixes it.
- Do not open this space inside another vault: Claude Code would also load that vault's CLAUDE.md.

## Good to know

- Nothing is saved without your yes.
- Ask "how does this work?" any time; the agent reads this guide.
- <one or two tips specific to their profile, e.g. "markets and decisions take drafts early; competitor profiles wait until analysed">
- <feasibility notes from setup, e.g. "access to repository X requested — until then, code analysis is off">
```
