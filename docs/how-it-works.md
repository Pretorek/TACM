# How TACM works

Contents
1. One folder, three spheres
2. Knowledge that knows when it stops being true
3. Ripple: how far a change goes
4. Context packs: reading less, knowing more
5. Builds: from knowledge to something made
6. Seeing the space
7. You stay in charge
8. What costs tokens and what does not

---

## 1. One folder, three spheres

```mermaid
flowchart LR
    subgraph EXPLORE
      S[("sources/<br/>links · videos · papers · notes")]
      W["work/<br/>rounds: overview → first principles → deep dive"]
    end
    subgraph KNOW
      K["knowledge/<br/>nodes + map<br/>files say what they stand on"]
    end
    subgraph BUILD
      A["artifacts/<br/>pages · reports · diagrams"]
      B["builds/<br/>an app · a board · a course<br/>here or in another repo"]
    end
    S --> W -->|save point: your yes| K
    K --> A
    K --> B
    K -.->|context for the next round| W
```

You work as in a chat. What you bring in lands in `sources/` exactly as received, with where
it came from and when. Topics are thought through in rounds in `work/`, so conclusions are not
rushed. What is settled becomes knowledge at a save point, after your yes. Knowledge can then
become something built, or simply stay as knowledge you ask questions of.

The folders are the same in every space. What differs is the knowledge inside: nodes named in
your vocabulary (`concepts`, `requirements`, `observations`, `decisions`…), connected by a map
in `knowledge/index.md`.

## 2. Knowledge that knows when it stops being true

Every knowledge file says what it stands on, and remembers a short hash of what it saw:

```yaml
---
type: Component
title: MOSFET choice
status: stable
based_on:
  - { path: knowledge/requirements/power.md, hash: 3f9a1c2e }
---
```

When `power.md` changes, its hash no longer matches. `tacm.py check` finds every file in that
situation in milliseconds, without a model and without tokens. Three relations trigger review
(`based_on`, `implements`, `verifies`); two are informative (`supersedes`, `relates_to`).

States matter as much as content:
- `refuted`: a claim proven wrong. It stays in the space (knowing what is *not* true saves you
  from trying it again) and flags everything that stood on it.
- `supersedes`: a newer version of a source or a file; everything built on the old one is flagged.
- A link to a folder follows a stream: new observations flag the synthesis made before them.

## 3. Ripple: how far a change goes

`check` flags only direct dependents, so a change never causes an avalanche of alarms. `ripple`
shows how far it *could* go. From the drone example, after the battery decision moved from 4S
to 6S (the new decision `supersedes` the old one):

```
✎ knowledge/decisions/2026-10-03-battery-4s.md  (has a newer version)
 ├─ 🔴 knowledge/components/mosfets.md  (based_on)
 │  ├─ ⚪ artifacts/design-summary.md  (based_on)
 │  └─ ⚪ builds/power-board/bom.md  (based_on)
 ├─ 🔴 knowledge/requirements/power-budget.md  (based_on)
 └─ 🔴 builds/power-board/BUILD.md  (based_on)
```

<p align="center"><img src="../assets/ripple.png" alt="Ripple mode of the live map: the change of the battery decision lights up the files that stood on it, down to the board in the Build column" width="100%"></p>

🔴 needs review now. ⚪ follows only if its parent actually changes after review. You review
with the agent one file at a time: it reads the change and the dependent, proposes an edit or
"no change, because…", you approve, it stamps.

## 4. Context packs: reading less, knowing more

Before a task the agent asks the script what the task needs:

```
📦 Context pack: "choose the MOSFETs for 6S"
   5 file(s) · ~2.4k tokens · 9% of knowledge (~26k)
   - knowledge/components/mosfet.md          (match)
   - knowledge/requirements/power.md         (mosfet.md stands on it)
   - knowledge/decisions/battery-6s.md       (power.md stands on it)
   ...
```

Matches by path, title, description and body, then what they stand on, within a token budget.
The agent reads those files, and more only if the task proves it needs more. The same pack is
what a subagent or a build session receives.

## 5. Builds: from knowledge to something made

`/tacm build` creates `builds/<name>/BUILD.md`, a manifest that says what the build follows:

```yaml
---
type: Build
title: Power board
location: here            # or ../drone-firmware (another repository)
based_on:
  - { path: knowledge/requirements/power.md, hash: … }
---
```

- **Here**: the build's files live in `builds/<name>/`, in the same repository.
- **Another repository**: the manifest stays in the space, so the build is still checked; the
  other repository's `CLAUDE.md` points back to the space for knowledge and checks.

Either way, when the knowledge under a build changes, the build lights up. A build never edits
knowledge: what it teaches comes back through a save point.

## 6. Seeing the space

- **`/start`**: the three spheres, what changed, what is next and how much context it needs.
- **Status line**: `◆ Drone power board │ EXPLORE 12 ▸3 · KNOW 24 ⚠2 ✎3 · BUILD 2 🔗1`.
- **Live map** (`space.html`): Explore | Know (one column per layer of the map) | Build. Every
  file coloured by state; hover to see what it stands on and what stands on it; ⚡ Ripple
  highlights every open change. Opens in any browser and in the Claude app's browser pane.
- **Receipt** at `/close`: files read and written, share of the space read, graph state.

## 7. You stay in charge

- Every write is proposed first; save points ask once for a whole list.
- Edits in `knowledge/` go through Claude Code's own `ask` permission: you see a prompt.
- A flow running unattended cannot write to `knowledge/`: a hook denies it.
- Using a tool, skill or connector, and writing outside the space (Notion, Jira, email), are
  always separate questions.

## 8. What costs tokens and what does not

| Step | Who does it | Tokens |
|---|---|---|
| What changed, who is affected (`check`, `ripple`) | script | 0 |
| Which files a task needs (`context`) | script | 0 |
| Status line, live map, receipt | script | 0 |
| Where we are (`/start`) | a few small maps + a brief of ≤100 lines | small |
| Thinking, writing, reviewing | the model, on the files that matter | the work itself |
