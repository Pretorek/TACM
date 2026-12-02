---
paths:
  - "knowledge/**"
  - "artifacts/**"
  - "builds/**"
---

# Knowledge files (and what stands on them)

Every file in a node has this frontmatter (only `type` is required):

```yaml
---
type: Process                      # any type the space names
title: Monthly settlement
description: From logged hours to the contractor's invoice.
status: stable                     # draft | stable | review | refuted
generated: { by: claude-code/<model>, at: 2026-10-11T12:00:00Z }
accepted:  { by: human:<name>,       at: 2026-10-11T12:05:00Z }
based_on:                          # review relations: a change upstream flags this file
  - { path: knowledge/domain/regulations/x.md, hash: a1b2c3d4 }
implements: []
verifies: []
supersedes: []                     # info relations: no review
relates_to: []
---
```

- `accepted` is filled at the save point; nothing enters `knowledge/` without it.
- Write link paths only; hashes are written by `tacm.py stamp`, never by hand.
- The hash covers the target's body and `status`; editing other metadata does not flag dependents.
- A link to a folder (`knowledge/observations/`) follows a stream: any new file there flags this one.
- Links between nodes must follow the map (`Reads from`); `tacm.py check` warns otherwise.
- Each node has an `index.md`: a pointer to the map plus one line per file. No relations there.
- Reviewing a flagged file: read the upstream change and this file, propose an edit or
  "no change", and after approval set `status: stable` and stamp again.
- `status: refuted` flags everything that stood on this file. A refuted file stays: knowing
  what is not true stops the same mistake being made twice.
- `status: review` marks a flagged file whose fix was postponed ("Not now").
- A `matured` node may hold `status: draft` for a claim or proposal not yet confirmed.
- A new version of a source is a new file whose frontmatter says `supersedes: [old path]`;
  `tacm.py check` then flags every file still built on the old version.

## Artifacts and builds

Markdown files in `artifacts/` and `builds/` may carry the same frontmatter (`type`, `title`,
`status`, `based_on`…). Then they are checked like knowledge: when what they stand on
changes, they are flagged. Every build has `builds/<name>/BUILD.md` (rules: `builds.md`).
