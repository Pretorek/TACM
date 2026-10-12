---
paths:
  - "capabilities/flows/**"
  - "work/flows/**"
---

# Flows

- Definition: `capabilities/flows/<name>/FLOW.md` + `stages/NN_<name>/CONTEXT.md`.
- Runs: `work/flows/<name>/runs/<YYYY-MM-DD>/NN_<name>/output/` + `handoff.md`.
- A flow has no factory of its own: standing rules come from `knowledge/` via the map.
- The last stage is always `handoff`: proposals only, never writes to `knowledge/`.
- Stage `CONTEXT.md` is declarative ("given X, produce Y following Z"), under 80 lines,
  five headings: Input / What I do / Output / Gate / Check.
- Keep the last 5 runs; older runs → `archive/`.
