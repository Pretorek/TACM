# Drone power board — your guide

You are learning power electronics by designing your own 4-in-1 ESC and power board for a
5-inch quad. This space keeps what you learn, connects it, and keeps the board in step with it.

## How a day looks

1. Open Claude Code here and type `/start`. You see the three spheres (Explore · Know · Build),
   what changed and what is next.
2. Just talk. Ask, paste a link or a video, ask for research. Example: "Here is a teardown
   video of a 6S ESC — does it change anything for our FETs?"
3. The agent thinks topics through in rounds and keeps them in `work/`, with a diagram at the end of every round.
4. When something is decided, learned or ready, it shows one save list. Answer Yes / Change / Not now.
5. End with `/close`. It saves what is left, writes the session note, asks what's for
   tomorrow and prints a short receipt of the session.

## Explore → Know → Build

- **Explore:** videos, datasheets, application notes, forum threads and your bench notes.
- **Know:** concepts you understood, requirements and decisions, chosen parts, bench results.
- **Build:** the board itself in `builds/power-board/` and a one-page design summary.

## What lives where

| Folder | What you will find |
|---|---|
| `sources/` | videos (`video/`), datasheets and app notes (`papers/`), forum pages (`web/`), your notes (`notes/`) |
| `work/` | analyses in rounds (`mosfet-heat/`, `battery-choice/`); `work/plan.md` is your task list |
| `knowledge/concepts/` | how power electronics works: switching, losses, heat, ratings |
| `knowledge/decisions/` | battery, frame and approach, with reasons |
| `knowledge/requirements/` | what the board must do: currents, voltages, size, weight |
| `knowledge/components/` | chosen parts and the design claims about them |
| `knowledge/observations/` | one file per bench session |
| `knowledge/tests/` | claims tested on the bench, with result |
| `knowledge/learnings/` | what the bench keeps telling us |
| `artifacts/` | the design summary for the build log and the forum |
| `builds/` | the power board: BOM and design notes (`BUILD.md` says what it stands on) |
| `archive/` | outdated files, kept but out of the way |

## Your knowledge map

```mermaid
graph LR
  sources[(sources)] --> concepts & decisions & components & observations
  concepts --> decisions & requirements & components
  decisions --> requirements & components
  requirements --> components & tests
  components --> tests
  observations --> tests & learnings
  tests --> learnings
```

What the arrows mean in practice:
- **A decision changes** (say, 4S → 6S) → the requirements and parts built on it are flagged,
  and so is the board in `builds/`.
- **A bench test refutes a claim** → everything that stood on it lights up, the board included;
  the claim stays as `refuted`, so the same mistake is not made twice.
- **A new bench session arrives** → the learnings are flagged as "N newer files".
- **A datasheet gets a new revision** → the parts chosen from the old one are flagged.

## Seeing your space

- **Status line** at the bottom of the terminal: the three spheres, ⚠ files to review, ✎ drafts.
- **Live map** `space.html`: open it in a browser (or click it in the Claude app). Every file
  coloured by state; hover to see what it stands on; ⚡ Ripple shows what a change affects.
- **Receipt** at `/close`: what the session read and wrote.

These cost no tokens: they are produced by a script from your files.

## What the agent may use

- `capturing-sources` — web research, videos (with yt-dlp), datasheets into `sources/`.
- `building-from-knowledge` — keeps the board in step with knowledge.
- `tacm.py` — status, check, ripple, context packs, live map, receipt.
- `yt-dlp` — video transcripts.

The agent always asks before using any of them.

## Commands

| Command | What it does |
|---|---|
| `/start` | opens a session |
| `/close` | closes a session |
| `/tacm change` | reshapes this space (new node, new block, new connector) |
| `/tacm flow` | designs a repeatable procedure |
| `/tacm build` | starts a build on your knowledge (here or in another repository) |
| `/flow run <name>` | runs a flow |

## Good to know

- Nothing is saved without your yes.
- Ask "how does this work?" any time; the agent reads this guide.
- Before a task the agent loads only the files it needs (a context pack), not the whole space.
- `concepts`, `decisions` and `observations` take drafts early; `requirements`, `components`,
  `tests` and `learnings` wait until a topic was grilled.
- A claim is not a fact until its bench test says so.
