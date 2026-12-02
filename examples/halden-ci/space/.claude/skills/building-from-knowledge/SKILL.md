---
name: building-from-knowledge
description: This skill starts and maintains builds in a TACM space - turning accepted knowledge into something made (an application, a website, a hardware design, a course) either in builds/<name>/ inside the space or in another repository linked back to it - and keeps each build in step when the knowledge under it changes. Use it for /tacm build, when the user wants to build, code or make something from what the space knows, or when check flags a build.
---

# Building from knowledge

Knowledge stays in the space; the build follows it. The link between them is one manifest,
`builds/<name>/BUILD.md` (rules: `.claude/rules/builds.md`).

## Start a build

Copy into your reply:

```
- [ ] 1. What and where
- [ ] 2. What it stands on (context pack)
- [ ] 3. Preview → [Accept] [Change]
- [ ] 4. Create the manifest (and link the other repository)
- [ ] 5. Stamp, check, view
```

### 1. What and where

Ask in one message: what are we building (one sentence), and where should its files live:
- **here** → `builds/<name>/` in this space: best for documents, sites, hardware designs,
  courses, small apps; one repository, one history.
- **another repository** → an existing or new repo (give the path): best for real software
  with its own tooling, CI and collaborators.

### 2. What it stands on

Run `python3 capabilities/tools/tacm.py context "<what we build>"`. From the pack, choose
the knowledge files the build follows (requirements, decisions, designs, concepts). Prefer
`stable` files; a `draft` is allowed but named in the preview as a risk.

### 3. Preview

```
🔨 Build: <name> — <one sentence>
   location   here (builds/<name>/)   |   ../<repo>
   follows    knowledge/requirements/power.md · knowledge/decisions/…  (N files, M drafts)
   parts      <first parts: e.g. schematic notes, BOM, firmware config>
   first step <the first concrete thing to make>
[Accept] [Change]
```

### 4. Create

1. `builds/<name>/BUILD.md` with `type: Build`, `title`, `description`, `status: stable`,
   `location`, `based_on` (paths only). Body: purpose, parts (each with the knowledge it
   follows), how to run or check it, current state.
2. A line in `builds/index.md`.
3. **Another repository** (ask before writing there): add this block to its `CLAUDE.md`
   (create the file if missing), with the real relative path:

```markdown
<!-- tacm:build:start -->
## Knowledge for this repository

This repository is the build `<name>` of the TACM space at `<path to space>`.
Knowledge lives there, not here; do not copy it.
- Before a task: `python3 <path to space>/capabilities/tools/tacm.py context "<task>"` and read those files.
- At session start: `python3 <path to space>/capabilities/tools/tacm.py check builds/<name>`;
  if it flags anything, the knowledge under this build changed: tell the user before coding.
- What this work teaches (a measurement, a decision, a failed approach) goes back to the
  space through a save point there, never by editing its knowledge from here.
<!-- tacm:build:end -->
```

### 5. Stamp, check, view

`tacm.py stamp builds/<name>/BUILD.md`, then `tacm.py check` and `tacm.py view`.

## Work on a build

- Before a task: a context pack for the task; build from those files, cite them in specs.
- New markdown parts (spec, BOM, test plan) may have their own `based_on` and are stamped
  at the save point like knowledge.
- When the build reveals something (it does not fit, a test fails, a part is unavailable),
  propose the knowledge change through a save point: the build never edits knowledge.

## When check flags a build

1. `tacm.py ripple <changed knowledge file>` shows which builds and parts are affected.
2. Read the change and the affected parts; propose concrete edits (or "no change, because…").
3. After approval: edit the build, then `tacm.py stamp` the manifest and changed parts;
   `tacm.py check` must come back clean for this build (`check builds/<name>`).
