---
paths:
  - "work/**"
---

# Analyses in work/

- One analysis = one folder `work/<topic>/` with `_analysis.md`:

```yaml
---
about: [knowledge/design/agent-runtime.md]   # what it concerns
goal: How change X affects the agent's behaviour
status: active        # active | parked | done | failed
---
```

- Rounds of grilling are versions: `v1.md` overview, `v2.md` breakdown, `v3.md` deep dive.
  Never overwrite a round; start the next one.
- List each analysis in `work/index.md` with one line.
- When done: conclusions → `knowledge/` (save point), report → `artifacts/`,
  only working drafts → `archive/`. Set `status: done`.
