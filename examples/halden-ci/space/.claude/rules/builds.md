---
paths:
  - "builds/**"
---

# Builds

A build turns knowledge into something made: an app, a site, a board, a course.

- Every build has a manifest `builds/<name>/BUILD.md`:

```yaml
---
type: Build
title: Flight controller power board
description: 6S power stage and 5 V / 9 V rails for a 5-inch drone.
status: stable
location: here               # here = files in builds/<name>/ ; or a path: ../drone-firmware
based_on:                    # the knowledge this build follows (stamped like knowledge)
  - { path: knowledge/requirements/power.md, hash: … }
  - { path: knowledge/decisions/2026-10-02-battery-6s.md, hash: … }
---
```

- Body of `BUILD.md`: what is built, the parts and which knowledge each part follows, how
  to run or check it, current state.
- Markdown files inside the build (specs, BOM, design notes) may carry their own `based_on`.
  Code does not carry frontmatter: the manifest speaks for it.
- `location` other than `here`: the files live in another repository. The manifest stays in
  this space, so `tacm.py check` still flags the build. That repository's `CLAUDE.md` holds a
  short block pointing back here (written by the `building-from-knowledge` skill).
- A build never writes to `knowledge/` on its own: what the build teaches us (a measurement,
  a failed approach) comes back through a save point.
- List each build in `builds/index.md`.
